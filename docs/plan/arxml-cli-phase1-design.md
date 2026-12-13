# arxml-cli — AI-agent-facing CLI for direct arxml editing (Phase 1 design)

Status: approved design, not yet implemented (2026-12-13).
Reference UX: sibling project `../rhapsody-cli` (registry-driven argparse, CRUD symmetry, JSON output contract, dry-run safety).

## Why

py-armodel has complete PortInterface / AtomicSwComponent model classes and a round-trip-proven parser/writer, but every existing CLI (`armodel-component`, `arxml-dump`, ...) is a read-only reporter. An AI agent that wants to create or edit arxml today must write Python against the model API. `arxml-cli` gives agents a stateless command surface: one command = load file, mutate, save.

## Decisions

| Decision | Choice |
|---|---|
| Binary name | `arxml-cli` (new entry point beside existing tools; `armodel-component` stays as-is) |
| Phase 1 scope | PortInterface + AtomicSwComponent incl. full runnable access points + RTE events |
| Default output | JSON on stdout (humans use `--format text`) |
| Persistence | in-place save after mutation; `--dry-run` skips mutation+save, `--no-save` mutates without saving |
| Framework | stdlib argparse only, no new dependencies, Python 3.8 typing |

## Output contract (mirrors rhapsody-cli)

- stdout: **bare JSON payload** per command (no `{"ok": true}` wrapper); `--format text` for humans
- stderr: logs only (`[%(levelname)s] : %(message)s`)
- failure: exactly one JSON object on stderr —
  `{"ok": false, "error": {"category": "validation|execution|internal", "message": "...", "hint": "<next step>"}}`
- exit codes: `0` success, `1` execution failure, `2` usage/validation
- mutating commands accept `--dry-run` (preflight + plan report, no mutation, no save) and `--no-save`

## Layout

New package `src/armodel/cli/arxml_cli/` following the **rhapsody-cli skeleton** (`commands/` + `actions/`), with the CLI plumbing consolidated into one `cli/` package (rhapsody-cli's separate `exceptions/` and `exchange/` subpackages only pay off at its scale; here they collapse into `cli/errors.py` and `cli/schema.py`). Existing CLI modules untouched:

```
arxml_cli/
  __init__.py
  cli/                        CLI plumbing (consolidates rhapsody's cli/ + exceptions/ + exchange/)
    __init__.py
    main.py                   main() entry + single error funnel
    cli.py                    build_registry() + root parser + global -f/--file, --format (SUPPRESS re-registration for before/after-command flags)
    errors.py                 CliExecutionError(message, exit_code, category, hint)
    formatters.py             OutputFormatter (json default / text)
    path_resolver.py          AUTOSAR path resolution on document.find(), "stopped at X" reporting
    schema.py                 CommandCatalog for `arxml-cli help` (registry-derived) + PAYLOAD_SCHEMAS for --print-schema
    logging_config.py         stderr logging
  commands/                   thin group classes (one per domain)
    __init__.py
    abstract_command.py       AbstractCommand: register(subparsers) + get_actions()
    package_command.py
    interface_command.py
    component_command.py
    port_command.py
    runnable_command.py
    access_point_command.py
    event_command.py
  actions/                    ONE FILE PER SUBCOMMAND (rhapsody-cli rule)
    __init__.py
    abstract_action.py        AbstractAction: init_arguments(parser) / execute(ns)
    support.py                document load/save (ARXMLParserFactory/ARXMLWriterFactory), emit_result(),
                              confirm_or_dry_run(), load_json_payload() (inline / file / --input / '-')
    file/                     root commands: new.py, info.py, find.py (+ __init__.py, base.py)
    package/                  __init__.py, base.py, create.py, list.py, view.py, delete.py
    interface/                __init__.py, base.py, create.py, list.py, view.py, update.py, delete.py
    component/                __init__.py, base.py, create.py, list.py, view.py, update.py, delete.py
    port/                     __init__.py, base.py, create.py, list.py, view.py, update.py, delete.py
    runnable/                 __init__.py, base.py, create.py, list.py, view.py, delete.py
    access_point/             __init__.py, base.py, create.py, list.py, delete.py
    event/                    __init__.py, base.py, create.py, list.py, delete.py
```

Structural rules from rhapsody-cli carried over and enforced by a structure test (`tests/test_armodel/cli/arxml_cli/test_command_structure_rules.py`): one command = one action package; actions never import another command's package; shared domain behavior lives in that domain's `base.py`. `help`/`version` are registry root entries in `cli/cli.py` (no command package).

`pyproject.toml` `[project.scripts]`: `arxml-cli = "armodel.cli.arxml_cli.cli.main:main"` (same shape as rhapsody-cli's `rhapsody_cli.cli.main:main`).

## Command tree

```
arxml-cli [-f FILE] [--format json|text] CMD
  help | version
  info                                  # release, schema location, package tree, element counts
  file new PATH --release R23-11        # empty document: AUTOSAR.getInstance(); clear(); setARRelease
  find PATTERN [--type CLASS] [--limit N]
  package create PATH | list | view PATH | delete PATH
  interface create PATH --type {sender-receiver|client-server|parameter|nv-data|mode-switch|trigger} [payload]
          list [--type] | view PATH | update PATH [payload] | delete PATH
  component create PATH --type {application|service|ecu-abstraction|complex-device-driver|sensor-actuator|nv-block|service-proxy} [payload]
          list [--type] | view PATH | update PATH [payload] | delete PATH
  port create SWC-PATH NAME --kind {provide|require|provide-require} --interface IF-PATH [--com-spec payload]
        list SWC-PATH | view SWC-PATH --name N | update ... | delete SWC-PATH --name N
  runnable create SWC-PATH NAME [--symbol S] [payload: canBeInvokedConcurrently]
          list SWC-PATH | view SWC-PATH NAME | delete SWC-PATH NAME
  access-point create SWC-PATH RUNNABLE NAME --kind {data-send|data-receive-by-argument|data-receive-by-value|data-read|data-write|sync-server-call|async-server-call|mode-switch|parameter-access|internal-triggering|wait}
          --port PORT [--element DE-PATH]
          list SWC-PATH RUNNABLE | delete SWC-PATH RUNNABLE NAME
  event create SWC-PATH NAME --type {timing|operation-invoked|data-received|init|background|swc-mode-switch|internal-trigger-occurred|external-trigger-occurred|mode-switched-ack|data-receive-error|data-send-completed|data-write-completed|asynchronous-server-call-returns|transformer-hard-error}
          --start-on RUNNABLE [--period S | --operation PORT[/OP] | --data PORT[/DE] | --mode PORT[/GROUP] [--activation on-entry|on-exit] | --trigger PORT/TRIGGER]
          list SWC-PATH | delete SWC-PATH NAME
```

`-f/--file` is required for every command except `help`, `version` and `file new`.

## Payload schemas (`--print-schema` dumps these)

`interface create/update` — keys allowed per `--type`:

| type | keys |
|---|---|
| sender-receiver | `dataElements: [{name, type?, typeCategory?: implementation\|application}]`, `invalidationPolicies: [{dataElement, handleInvalid}]`, `isService?`, `serviceKind?` |
| client-server | `operations: [{name, arguments: [{name, direction: IN\|OUT\|INOUT, type?}], possibleErrorRefs?: [path]}]`, `errors: [{name, errorCode}]`, `isService?`, `serviceKind?` |
| parameter | `parameters: [{name, type?, typeCategory?}]` |
| nv-data | `nvDatas: [{name, type?, typeCategory?}]` |
| mode-switch | `modeGroup: {name, type}` (type = MODE-DECLARATION-GROUP path) |
| trigger | `triggers: [{name}]` |

`port create --com-spec` — `kind` must match the interface type (compatibility matrix):

| interface type | provide kinds | require kinds |
|---|---|---|
| sender-receiver | `nonqueued-sender`, `queued-sender` | `nonqueued-receiver`, `queued-receiver` |
| client-server | `server` | `client` |
| parameter | `parameter-provide` | `parameter-require` |
| nv-data | `nv-provide` | `nv-require` |
| mode-switch | `mode-switch-sender` | `mode-switch-receiver` |
| trigger | (none — no com-spec) | (none) |

Com-spec payload keys: SR → `dataElement` (path), `initValue?`, `transmissionProps?`, `usesEndToEndProtection?`; CS → `operation` (path), `maxConcurrentClients?` (server) / empty (client); ModeSwitch → `modeGroup` (path); extra keys warn and are skipped (rhapsody convention).

`component create` payload: `symbol?`, `ports: [{name, kind: provide\|require\|provide-require, interface: path, comSpec?: {...}}]` (compound-create, rhapsody class-create style), `hardwareElements?: [path]` (ECU abstraction / CDD only), `sensorActuatorRef?` (sensor-actuator only).

`runnable create` payload: `symbol?`, `canBeInvokedConcurrently?`.

`access-point` semantics per kind — resolved into instance refs / accessed variables:

| kind | wiring |
|---|---|
| data-send | `VariableAccess.setAccessedVariable` → `portPrototypeRef` (P-PORT-PROTOTYPE) + `targetDataPrototypeRef` (VARIABLE-DATA-PROTOTYPE); `--element` optional for struct roots |
| data-receive-by-argument / by-value / data-read / data-write | same accessed-variable shape against the R port |
| sync-server-call / async-server-call | `ServerCallPoint.setOperationIRef(ROperationInAtomicSwcInstanceRef)` = context port + target CLIENT-SERVER-OPERATION (`--element`) |
| mode-switch | mode-group instance ref = context port + target MODE-DECLARATION-GROUP |
| parameter-access | parameter instance ref = context port + target PARAMETER-DATA-PROTOTYPE (or nested app element) |
| internal-triggering | no external ref (creates InternalTriggeringPoint) |
| wait | WaitPoint (future; creates element only) |

`event` ref resolution: `--start-on` resolves a RunnableEntity inside the same SwcInternalBehavior → `RefType(dest="RUNNABLE-ENTITY")` via `setStartOnEventRef`. Per-type refs: timing → `setPeriod(TimeValue)` (seconds); operation-invoked → `POperationInAtomicSwcInstanceRef` (context P port + operation); data-received → `RVariableInAtomicSwcInstanceRef` (context R port + data element); swc-mode-switch → `setModeIRefs` + `setActivation`; external-trigger-occurred → `RTriggerInAtomicSwcInstanceRef`.

## Semantics

- **Addressing** = AUTOSAR path `/Pkg/Sub/Elem` (the model's `fullName`). On `create`, missing intermediate ARPackages are auto-created (`ARPackage.createARPackage` is idempotent).
- **Preflight before any mutation**: every cross-reference (interface on port, datatype on data element, port/operation/mode-group in instance refs) resolves through `document.find` with dest validation; failures abort with exit 2 and a hint (e.g. `Could not resolve '/Pkg/If' — stopped at 'Pkg' (no element 'If')`, or `run 'arxml-cli file new' first` when the file is missing).
- **Kind↔interface compatibility** enforced at port create/update per the matrix above.
- **Model wiring uses existing idempotent factories only** (never raw constructors of abstract classes):
  - interfaces: `pkg.createSenderReceiverInterface/createClientServerInterface/createParameterInterface/createNvDataInterface/createModeSwitchInterface/createTriggerInterface` + `createDataElement/createOperation/createArgumentDataPrototype/createApplicationError/createParameterDataPrototype/createNvData/createModeGroup/createTrigger`; element typing via `setTypeTRef(TRefType(dest=..., value=...))` (`SWComponentTemplate/Datatype/DataPrototypes.py`)
  - components: ARPackage factory hub `createApplicationSwComponentType/createServiceSwComponentType/createEcuAbstractionSwComponentType/createComplexDeviceDriverSwComponentType/createSensorActuatorSwComponentType/createNvBlockSwComponentType/createServiceProxySwComponentType` (`GenericStructure/GeneralTemplateClasses/ARPackage.py`)
  - ports: `swc.createPPortPrototype/createRPortPrototype/createPRPortPrototype` + `setProvidedInterfaceTRef/setRequiredInterfaceTRef/setProvidedRequiredInterfaceTRef` + `addProvidedComSpec/addRequiredComSpec` (`SWComponentTemplate/Components/__init__.py`); com-spec objects are constructed bare + configured via chained setters (`Communication.py`)
  - behavior: `swc.createSwcInternalBehavior("InternalBehavior")` → `createRunnableEntity` (`setSymbol(CIdentifier)`, `setCanBeInvokedConcurrently(Boolean)`) → access-point factories `createDataSendPoint / createDataReceivePointByArgument / createDataReceivePointByValue / createDataReadAccess / createDataWriteAccess / createSynchronousServerCallPoint / createAsynchronousServerCallPoint / createModeSwitchPoint / createParameterAccess / createInternalTriggeringPoint / createWaitPoint` (`SwcInternalBehavior/__init__.py`); accessed variable via `AutosarVariableRef.setPortPrototypeRef/setTargetDataPrototypeRef` (`SwcInternalBehavior/DataElements/`)
  - events: the 17 `createXxxEvent` factories on SwcInternalBehavior + `RTEEvent.setStartOnEventRef`, `TimingEvent.setPeriod`, `OperationInvokedEvent.setOperationIRef`, `DataReceivedEvent.setDataIRef`, `SwcModeSwitchEvent.setActivation/setModeIRefs`, `ExternalTriggerOccurredEvent.setTriggerIRef` (`SwcInternalBehavior/RTEEvents.py`); instance refs from `SWComponentTemplate/Components/InstanceRefs.py`
- **Persistence**: mutating commands load → mutate → `ARXMLWriterFactory.create_for_document(document, {}).save(FILE)` in place (the writer runs XSD validation before writing). Release is sniffed from the file by the parser factory; only `file new` needs `--release` (must be a key of `armodel.release.RELEASE_XSD_MAPPINGS`).
- **UUIDs**: created `Identifiable` elements get a fresh `uuid4` via `Identifiable.setUuid` and are registered with `document.addARObject` so the duplicate-UUID checker stays meaningful.
- **Idempotency**: factories are idempotent (rerunning a create returns the existing element); create payloads that add children append only new names, so agents can retry safely.

## Tests (`tests/test_armodel/cli/`)

- Unit: registry/catalog integrity (every group registered, `help` catalog parses), structure rules (one command = one action package, no cross-command imports), payload loader (inline / file / stdin / unknown-key warning), kind↔interface compatibility matrix, path-resolution error reporting, error-envelope rendering, exit codes.
- Functional (temp files, in-process `main()` invocation): `file new` → package create → SR interface with typed data element → CS interface with operation + arguments + application error → component with ports + com-specs → runnable + access points + timing/operation-invoked/data-received events → save → **re-load with ARXMLParser and assert the object graph**; XSD-valid output; `--dry-run` leaves the file byte-identical; invalid `--com-spec` exits 2 without touching the file; idempotent re-create.

## Implementation steps

1. `cli/` package (`main`, `cli`, `errors`, `formatters`, `path_resolver`, `schema`, `logging_config`) + `actions/abstract_action.py` + `actions/support.py`
2. root registry entries `help`/`version` + `actions/file/` (`new`, `info`, `find`)
3. `commands/package_command.py` + `actions/package/`
4. `commands/interface_command.py` + `actions/interface/`
5. `commands/component_command.py` + `actions/component/`
6. `commands/port_command.py` + `actions/port/` (com-spec dispatch matrix in `port/base.py`)
7. `commands/runnable_command.py` + `commands/access_point_command.py` + `commands/event_command.py` + `actions/runnable/` + `actions/access_point/` + `actions/event/`
8. entry-point wiring, structure test, tests, `npm run black`, `npm run lint`, full battery via `python scripts/run_tests.py`

## Constraints

- Python 3.8 typing only (`typing.Optional[T]`, `typing.cast`; never `X | None`)
- stdlib argparse; no new dependencies
- no comments in source; Black at 200 chars; `ty check src/armodel` stays green
- do not modify existing `src/armodel/cli/*` modules

## Out of scope (later phases)

CompositionSwComponentType + connectors, datatype CRUD (ImplementationDataType/ApplicationDataType), SystemTemplate, bulk `import` plan documents with `--print-schema` offline validation, `demo` walkthroughs, text/table formatter refinements.
