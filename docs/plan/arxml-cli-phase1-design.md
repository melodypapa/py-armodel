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

New package `src/armodel/cli/arxml_cli/` (compact mirror of rhapsody-cli layering; existing CLI modules untouched):

| File | Purpose |
|---|---|
| `errors.py` | `CliError(message, exit_code, category, hint)` |
| `support.py` | `AbstractAction` base (`register(subparsers)` / `run(ns)`), document load/save via `ARXMLParserFactory.create_from_file` / `ARXMLWriterFactory.create_for_document` (`armodel/arxml_io.py`), `emit_result()`, path resolution on top of `document.find()` with "stopped at X" reporting |
| `payload.py` | JSON payload loading (inline `{...}` string, file path, `--input FILE`, `-` = stdin), unknown-key warnings, per-command schema registry for `--print-schema` |
| `catalog.py` | `arxml-cli help` catalog derived from the live registry (cannot drift from the parser) |
| `cli.py` | `build_registry()`, root parser with global `-f/--file FILE` + `--format {json,text}` accepted before/after the command (SUPPRESS re-registration trick), `main()` single error funnel, stderr logging |
| `cmds_package.py` | package group + actions |
| `cmds_interface.py` | interface group + actions |
| `cmds_component.py` | component group + actions |
| `cmds_port.py` | port group + actions |
| `cmds_behavior.py` | runnable / access-point / event groups + actions |

`pyproject.toml` `[project.scripts]`: `arxml-cli = "armodel.cli.arxml_cli.cli:main"`.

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

- Unit: registry/catalog integrity (every group registered, `help` catalog parses), payload loader (inline / file / stdin / unknown-key warning), kind↔interface compatibility matrix, path-resolution error reporting, error-envelope rendering, exit codes.
- Functional (temp files, in-process `main()` invocation): `file new` → package create → SR interface with typed data element → CS interface with operation + arguments + application error → component with ports + com-specs → runnable + access points + timing/operation-invoked/data-received events → save → **re-load with ARXMLParser and assert the object graph**; XSD-valid output; `--dry-run` leaves the file byte-identical; invalid `--com-spec` exits 2 without touching the file; idempotent re-create.

## Implementation steps

1. `errors.py` + `support.py` + `payload.py` + `catalog.py`
2. `cli.py` (registry, global flags, error funnel) + root commands `help`/`version`/`info`/`file new`/`find`
3. `cmds_package.py`
4. `cmds_interface.py`
5. `cmds_component.py`
6. `cmds_port.py` (com-spec dispatch matrix)
7. `cmds_behavior.py` (runnable / access-point / event)
8. entry-point wiring, tests, `npm run black`, `npm run lint`, full battery via `python scripts/run_tests.py`

## Constraints

- Python 3.8 typing only (`typing.Optional[T]`, `typing.cast`; never `X | None`)
- stdlib argparse; no new dependencies
- no comments in source; Black at 200 chars; `ty check src/armodel` stays green
- do not modify existing `src/armodel/cli/*` modules

## Out of scope (later phases)

CompositionSwComponentType + connectors, datatype CRUD (ImplementationDataType/ApplicationDataType), SystemTemplate, bulk `import` plan documents with `--print-schema` offline validation, `demo` walkthroughs, text/table formatter refinements.
