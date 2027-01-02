# Sync todo: Group 16 — Ethernet Fibex

Input: full-repo orphan audit 2026-09-23 (unstamped ∧ untracked, M2 only) · Queue order = row order
(resume = first class row still `[ ]`; all class rows `[x]` = sync finished — Rule 0017.3)
> **Rule — already-verified short-circuit (added 2026-09-04):** before running the 9-step
> sync for a row, check whether the class already carries `# Spec verified: <RELEASE>` or
> `# XSD verified: <xsd-file>` in its own class body (verify the marker in the source — a
> row in this todo is not proof). If it does **and** a quick deviation check finds nothing
> new (base vs the spec `Base` closure, member types vs its table, verbatim docstrings,
> reader/writer coverage, checklist shape per Rules 0002/0012), **skip the 9 steps**: mark
> the row `- [x] <Class> — already verified (<marker>, <file>)` and move on. If the check
> finds a new deviation, do **not** mark it verified — keep the row queued, run the steps
> for the deviation only, and record it in Step 8 (Rule 0012.3: an existing marker is not
> proof).

> **Parent-dependency audit 2026-09-26 (all Group1-20 pending rows, spec-table Base chains):** every pending row's Base row extracted from the R23-11/R4.3.1 markdown (260/293 found; 33 = enums/XSD-only/user-arbitrated) and every parent classified against src stamps + the queue. Findings: DiagnosticEnvCompareCondition (Group14) and MixedContentForUnitNames (Group8) queued NEW above their children; DiagnosticEnvModeElement row-header Base corrected. ESTABLISHED SKIPS (no rows, per precedent): UploadableDesignElement / UploadablePackageElement (attribute-less abstract bases, empty XSD groups — most-derived-base collapse, Group5-audit precedent; appear in Base cells of InitialSdDelayConfig / MacMulticastGroup rows below); AREnum leaf classes (no Base row by construction); the Firewall member-rule family (user arbitration 2026-08-31: no Class table in either corpus → skipped, see Group1 FirewallRule Done row); ARList (resolved under "List", FO GST Table 9.8, Group9 row).

## Queue (dependency-first)

- [ ] `RuntimeAddressConfigurationEnum` — AREnum — R4.3.1 markdown · Table 6.121 (TPS_SystemTemplate), p.320 — commit f24d8b53b (# Spec verified: R4.3.1, stamped 2026-10-05; 9b batch fix — `# Spec:` normalised to the R4.3.1-fallback form (was the Rule-0019 combine shape)) — **versions drift re-sync queued per issue #1215** (prior R4.3.1 sync (commit f24d8b53b) kept as audit trail; previous stamp `# Spec verified: R4.3.1` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit f24d8b53b): Deviations — see feat note above; Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-05** (batch review, user-approved); marker `# Spec verified: R4.3.1` written; commit f24d8b53b. 9a: per-class mirror + reader/writer tests green; ruff + black clean on all touched files; AST checklist==methods in source order.
  - commit: c5bb32232 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — class body already spec-faithful (prior unstamped sync) — 6-col checklist + mirror test added
  - [—] Step 5 — N/A standalone enum
  - [—] Step 6 — N/A standalone enum

- [ ] `IpAddressKeepEnum` — AREnum — R23-11 markdown · Table 6.138 (CP_TPS_SystemTemplate), p.466 — commit 161a1b821 (# Spec verified: R23-11, stamped 2026-10-05; 9b batch fix — `# Spec:` release suffix dropped) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit 161a1b821) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 161a1b821): Deviations — see feat note above; Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-05** (batch review, user-approved); marker `# Spec verified: R23-11` written; commit 161a1b821. 9a: per-class mirror + reader/writer tests green; ruff + black clean on all touched files; AST checklist==methods in source order.
  - commit: c5bb32232 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — class body already spec-faithful — 6-col checklist + mirror test added
  - [—] Step 5 — N/A standalone enum
  - [—] Step 6 — N/A standalone enum

- [ ] `Ipv6AddressSourceEnum` — AREnum — R23-11 markdown · Table 6.140 (CP_TPS_SystemTemplate), p.467 — commit a8fad1211 (# Spec verified: R23-11, stamped 2026-10-05; 9b batch fix — `# Spec:` release suffix dropped) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit a8fad1211) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit a8fad1211): Deviations — see feat note above; Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-05** (batch review, user-approved); marker `# Spec verified: R23-11` written; commit a8fad1211. 9a: per-class mirror + reader/writer tests green; ruff + black clean on all touched files; AST checklist==methods in source order.
  - commit: c5bb32232 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — literal value fixed LinkLocalDoIP → linkLocal_doip (markdown literal; XSD 00052 token LINK-LOCAL--DOIP deviates, md-primary per Rule 0015)
  - [—] Step 5 — N/A standalone enum
  - [—] Step 6 — N/A standalone enum

- [ ] `Ipv4AddressSourceEnum` — AREnum — R23-11 markdown · Table 6.137 (CP_TPS_SystemTemplate), p.465 — commit 8c0771caf (# Spec verified: R23-11, stamped 2026-10-05; 9b batch fix — `# Spec:` release suffix dropped) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit 8c0771caf) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 8c0771caf): Deviations — see feat note above (literal AUTO_IP_DOIP = autoIp_doip; mirror test test_Ipv4AddressSourceEnum.py); Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-05** (batch review, user-approved); marker `# Spec verified: R23-11` written; commit 8c0771caf. 9a: per-class mirror + reader/writer tests green; ruff + black clean on all touched files; AST checklist==methods in source order.
  - commit: 6c97ddc10 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — queue-row add-back 2026-09-28 (class synced in the same commit as Ipv4Configuration/NetworkEndpoint but the row was omitted from this queue; member type of Ipv4Configuration.ipv4AddressSource — its row notes "ipv4AddressSource now typed Ipv4AddressSourceEnum"; Group6 pending-resolution note lists it too) — class body carries `# Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.137, p.465` checklist, NO `# Spec verified:` yet
  - [—] Step 5 — N/A standalone enum
  - [—] Step 6 — N/A standalone enum

- [ ] `DoIpEntity` — ARObject — R23-11 markdown · Table 6.150 (CP_TPS_SystemTemplate), p.471 — commit a20bd931e (# Spec verified: R23-11, stamped 2026-10-05; 9b batch fix — accessor checklist rows relocated out of `__init__`; `readARObject`/`writeARObject` added (XSD `AR:AR-OBJECT`)) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit a20bd931e) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit a20bd931e): Deviations — see feat note above; Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-05** (batch review, user-approved); marker `# Spec verified: R23-11` written; commit a20bd931e. 9a: per-class mirror + reader/writer tests green; ruff + black clean on all touched files; AST checklist==methods in source order.
  - commit: b1e4750b1 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — verbatim Note + typed doIpEntityRole; rw (getDoIpEntity/setDoIpEntity) already complete

- [ ] `TpPort` — ARObject — R23-11 markdown · Table 6.133 (CP_TPS_SystemTemplate), p.461 — commit 0f6b1c9bf (# Spec verified: R23-11, stamped 2026-10-05; 9b batch fix — checklist rebuilt; `Tags: atp.Status=obsolete` tail dropped (Rule 0012.2.5.2); `readARObject`/`writeARObject` added) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit 0f6b1c9bf) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 0f6b1c9bf): Deviations — see feat note above; Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-05** (batch review, user-approved); marker `# Spec verified: R23-11` written; commit 0f6b1c9bf. 9a: per-class mirror + reader/writer tests green; ruff + black clean on all touched files; AST checklist==methods in source order.
  - commit: b1e4750b1 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — verbatim Note + 2 attr notes (dynamicallyAssigned carries atp.Status=obsolete tag verbatim); rw via getTpPort/setTpPort complete

- [ ] `InitialSdDelayConfig` — ARObject — R23-11 markdown · Table 6.170 (CP_TPS_SystemTemplate), p.514 — commit 84dc59b64 (# Spec verified: R23-11, stamped 2026-10-03; Rule 0007 fix — relocated into `…::Fibex4Ethernet::ServiceInstances`) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit 84dc59b64) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 84dc59b64): Deviations — no open deviation. Recorded in `docs/examples/method_deviation_by_class.md` (`## InitialSdDelayConfig`, "No deviations" row + Note). Rule 0001.10 report: `SomeipSdServerServiceInstanceConfig` (4th `Aggregated by` parent) is a misplaced stub in `GenericStructure/GeneralTemplateClasses/ArObject.py` with no parser/writer handler — own sync needed; sibling SD-config helpers also miss the `readARObject`/`writeARObject` pair (to reconcile in their own passes); Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-03** (user); marker `# Spec verified: R23-11` written. 9a evidence: (2026-10-03): ruff clean + black clean on all 11 touched files; 478 passed on the mirror + touched parser/writer tests; `test_member_annotations.py` 3 passed; set-based checklist==methods 9/9 with every method test-covered and no `# Spec verified:` marker in the class block; full unit suite 17299 passed; integration round-trip 10 passed / 1 failed aggregate — the same 8 `*_SystemMapping.arxml` `file_compare` fixtures fail identically on a pristine HEAD worktree (missing `COMMUNICATION-DIRECTION` in SENDER-RECEIVER-TO-SIGNAL-MAPPING, unrelated to this class), so the delta is zero.
  - re-sync pass: Rule 0007 fix — spec Package is `…::Fibex4Ethernet::ServiceInstances`, so the class is relocated out of EthernetTopology.py into ServiceInstances.py (user-approved). The d7240be74 dedup had kept the wrong carrier.

- [ ] `EthernetPriorityRegeneration` — Referrable — R23-11 markdown · Table 3.74 (CP_TPS_SystemTemplate), p.128 — commit a513bd3ec (# Spec verified: R23-11, stamped 2026-10-03; Rule 0013.1 reader base-helper gap fixed, checklist rebuilt, stale suffix + bare-int test fixed) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit a513bd3ec) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit a513bd3ec): Deviations — none; `## EthernetPriorityRegeneration` "No deviations" entry added to `docs/examples/method_deviation_by_class.md` (both Table 3.74 attrs modeled with PDF types/multiplicity, base correct, symmetric reader/writer coverage). Report-only (other classes, untouched): sibling `CouplingPortTrafficClassAssignment` (Table 3.75) `priority` is `0..8` `attr` — its own sync row.; Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-03** (user); marker `# Spec verified: R23-11` written. 9a re-verified independently by the orchestrator: mirror + new parser + new writer + `test_member_annotations.py` 17 passed; full unit suite 17399 passed; ruff + black clean; set-based checklist==methods 5/5 source order; reader now calls `readReferrable` (S/T round-trip); integration 1 failed / 10 passed = the 8 known pre-existing `*_SystemMapping*.arxml` fixtures only (delta 0).
  - commit: b1e4750b1 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — verbatim Note + 2 attr notes; rw via readEthernetPriorityRegeneration complete
  - re-sync 2026-10-03 (Group16 Task 12; no `# Spec verified:` marker ⇒ full 9-step re-run): prior "steps 1-8" claim was false — reader missing the base `readReferrable` call (S/T + fragments dropped on round-trip), malformed checklist (accessor rows scattered inside `__init__`), stale ` (R23-11)` suffix on the `# Spec:` line, mirror test passed a bare `int`. Steps 1-8 reset to `[ ]` and walked in this session.
  - Step 1 finding: own Table 3.74, p.128 (pypdf absent → page taken from existing `# Spec:` line + plan); `Class` header confirmed (not Enumeration); Package `M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::EthernetTopology`; Aggregated by `CouplingPortDetails.ethernetPriorityRegeneration`; Base `ARObject , Referrable` → most-derived `Referrable`, `__init__(self, parent, short_name)`; 2 attrs displayed order = ingressPriority (PositiveInteger, 0..1, attr), regeneratedPriority (PositiveInteger, 0..1, attr) — source fields/base/docstrings match, defect is reader base-helper + checklist.
  - Step 9a evidence (2026-10-03, 9b pending — not run in this session): mirror `test_EthernetPriorityRegeneration.py` 6 passed; new parser `test_ethernet_priority_regeneration.py` 4 + new writer `test_ethernet_priority_regeneration.py` 4; `test_member_annotations.py` 3 = **17 passed** combined; relevant battery (SystemTemplate models + parser/ + writer/) **9461 passed**; `ruff check` clean + `black --check` clean on all 5 touched `.py` files (1 new parser test reformatted by black, still passing); set-based checklist==methods **5/5 in source order** (all methods test-covered), `# Spec:` = `AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 3.74, p.128`, **NO** `# Spec verified:`/`# XSD verified:` marker in the class block; `armodel.EthernetPriorityRegeneration` resolves + all 4 `get_type_hints` pins = `Optional[PositiveInteger]`; integration 1 failed / 10 passed — the known pre-existing 8 `*_SystemMapping.arxml` `file_compare` fixtures ("File length mismatch", none carries `ETHERNET-PRIORITY-REGENERATION`), delta 0 vs pristine HEAD baseline. Tree left dirty; no commit; no marker.

- [ ] `TimeSyncServerConfiguration` — Referrable — R23-11 markdown · Table 6.147 (CP_TPS_SystemTemplate), p.470 — commit 155cc2f7f (# Spec verified: R23-11, stamped 2026-10-03; Rule 0001.7 3-attribute reader/writer gap closed + malformed checklist rebuilt) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit 155cc2f7f) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 155cc2f7f): Deviations — none; `## TimeSyncServerConfiguration` "No deviations" entry added to docs/examples/method_deviation_by_class.md. Report-only: `TimeSynchronization.timeSyncServer` uses set/get for a Referrable child (Rule 0001.6, own queue row); Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-03** (user; instruction was to match the `TimeSyncClientConfiguration` checklist style, whose only difference was the `# Spec verified:` line ⇒ marker written). 9a re-verified independently by the orchestrator: mirror + new parser `test_time_sync_server_configuration.py` + new writer `test_time_sync_server_configuration.py` + `test_member_annotations.py` 13 passed; full unit suite 17347 passed; `ruff check` + `black --check` clean on 6 touched `.py` files; set-based checklist==methods 9/9 in source order (all methods tested); integration 1 failed / 10 passed = the 8 known pre-existing `*_SystemMapping*.arxml` `file_compare` fixtures only (delta 0). All four attrs now round-trip by value. Report-only: `TimeSynchronization.timeSyncServer` uses set/get for a `Referrable` child (Rule 0001.6, own queue row).
  - re-sync 2026-10-03 (Group16 Task 5): prior "steps 1-8" claim was false — zero code changes, malformed checklist, reader/writer gap. Steps 1-8 reset to `[ ]` and walked in this session.
  - Step 1 finding: own Table 6.147, p.470 (pypdf absent → page taken from existing `# Spec:` line); `Class` header confirmed; Base most-derived = `Referrable` → `__init__(self, parent, short_name)`; 4 attrs displayed order = priority/syncInterval/timeSyncServerIdentifier/timeSyncTechnology (all `0..1 attr`) matching the source. Defect: Rule 0001.7 — parser server branch set only `setTimeSyncTechnology`, writer only `TIME-SYNC-TECHNOLOGY`; PRIORITY/SYNC-INTERVAL/TIME-SYNC-SERVER-IDENTIFIER read/written nowhere. Checklist malformed — only the `__init__` row at top, accessor rows misplaced inside `__init__` as member comments.

- [ ] `CouplingPortAbstractShaper` — Identifiable — XSD-only abstract class — R23-11 XSD · xsd:group COUPLING-PORT-ABSTRACT-SHAPER (00052.xsd L23449, atp.Status="candidate") — commit f02e111f6 (# XSD verified: AUTOSAR_00052.xsd, RE-STAMPED 2026-10-04 after the registry retirement; Rule 0006 test rename + full XSD-only re-sync + registry retired) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit f02e111f6) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit f02e111f6): Deviations — the only deviation is the accepted registry mapping (documented in the checklist comment + `docs/examples/method_deviation_by_class.md` `## CouplingPortAbstractShaper`, whose stale "registry is empty / dispatch inert" sentence was corrected — the two children now register at import); no open naming/type/missing deviation; no Rule 0001.10 placeholder; no marker written (9b gate); Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-03** (user); marker `# XSD verified: AUTOSAR_00052.xsd` written. 9a re-verified independently by the orchestrator: 3 renamed mirror tests + `test_member_annotations.py` **28 passed**; FIFO dispatch **10 passed**; full unit suite **17389 passed**; ruff + black clean; set-based checklist==methods 4/4 source order, marker present post-stamp; integration 1 failed / 10 passed = the 8 known pre-existing `*_SystemMapping*.arxml` `file_compare` fixtures only (delta 0).
  - module: M2/AUTOSARTemplates/SystemTemplate/Fibex/Fibex4Ethernet/EthernetTopology.py
  - **2026-10-04 registry retired (user-approved) — 9b RE-CONFIRMED, stamp re-written.** Steps 1-8 above are the historical record of the 2026-09-30/10-03 pass and are left verbatim per the no-row-collapse rule. This pass changed the class contract, so the 2026-10-03 stamp was first removed (Rule 0012.3) and then re-written only after a fresh 9b. What changed: `_shaper_registry` + `registerShaper`/`getShaperClass`/`getShaperTag` and the 2 module-bottom `registerShaper` calls are **deleted**; `readCouplingPortFifoShaper` now compares the element name against the two XSD choice tags directly (parser) and `writeCouplingPortFifoShaper` picks the tag from the instance type (writer), so the code mirrors the `xsd:choice` instead of abstracting it. Side effects: the accepted registry deviation is **deleted** from `docs/examples/method_deviation_by_class.md` (superseded note added), the class checklist drops 4 rows → 1 (`__init__`), the untyped-accessor finding on the 3 helpers (Rule 0003) is gone, the `isolated_registry` test fixture and 4 registry-only tests are removed, the 2 sibling `test_registered_in_shaper_registry` tests became `test_is_coupling_port_fifo_shaper_choice_member`, and the writer round-trip test uses real shaper classes (both choice branches + both unsupported paths) instead of a fake registered tag. Also fixed a latent writer bug: the old code emitted an empty `<SHAPER/>` before validating the tag, so an unsupported shaper left a stray element — the tag is now resolved first. `Dict` import dropped from EthernetTopology.py; `CouplingPortAbstractShaper` import dropped from parser + writer (ruff F401). Same 2026-10-04 pass touched the two sibling classes (`CouplingPortAsynchronousTrafficShaper` / `CouplingPortCreditBasedShaper`): their registry-referencing comment is reworded to describe element-name dispatch; their `# Spec verified: R23-11` stamps are unaffected (no contract change). **9b (all 15 items PASS, user-confirmed 2026-10-04):** XSD-only status re-verified independently (0 captions + 0 class rows in R23-11 / R4.3.1 / R4.4.0 markdown; `xsd:group COUPLING-PORT-ABSTRACT-SHAPER` at L23449, empty `<xsd:sequence/>`, 0 `<xsd:element>`); base chain re-derived from scratch (`AR-OBJECT → REFERRABLE → MULTILANGUAGE-REFERRABLE → IDENTIFIABLE → COUPLING-PORT-ABSTRACT-SHAPER` at L23500-23504 / L23632-23636 ⇒ most-derived `Identifiable`, `__init__(parent, short_name)` correct); class docstring diffed char-for-char vs the XSD `<xsd:documentation>` = exact; 0 `# type:` comments; 0 self-assignments in `__init__`; checklist 1 row == 1 method in source order; no chained mutators; matched `readCouplingPortFifoShaper`/`writeCouplingPortFifoShaper` pair; `armodel.CouplingPortAbstractShaper` resolves, absent from `KNOWN_NAME_COLLISION_CLASSES`/`INTENTIONALLY_UNEXPORTED_MODULES`; deviation ledger shows `none` with no Rule 0001.10 placeholder ⇒ stamp warranted. 9a: shaper + Fibex models 451 passed; parser + writer 7483 passed; full unit suite 17474 passed; `test_member_annotations.py` 3 passed; `test_model_imports.py` 1 passed; `ruff check` clean; `black --check` clean (43 files); integration 10 passed / 1 failed = the 8 known `*_SystemMapping.arxml` `file_compare` fixtures, and **no fixture contains a shaper element** so delta 0. Commit deferred to a feature branch (never main); see the commit recorded on the row.
  - note (arbitration RESOLVED 2026-09-30): the 2026-09-28 "no own construct in any XSD" claim was WRONG — the XSD DOES carry the abstract class as the empty group COUPLING-PORT-ABSTRACT-SHAPER (L23449-23455, documentation "Abstract class for the definition of coupling port shapers." — matches the class docstring verbatim; mmt.qualifiedName="CouplingPortAbstractShaper"). KEEP as accepted deviation: the repo maps the XSD polymorphic choice (CouplingPortFifo.shaper, L23763: COUPLING-PORT-ASYNCHRONOUS-TRAFFIC-SHAPER | COUPLING-PORT-CREDIT-BASED-SHAPER) onto this registry-based abstract base + concrete subclasses; retirement (ConcreteTDEventVfb pattern) rejected — concrete children are real XSD classes. The two concrete children now exist as rows below and register themselves at import time (registry populated). Checklist rebuilt XSD-only (`# Spec:` cites the XSD group line; release column R23-11).
  - re-sync 2026-10-03 (Group16 Task 11): no `# XSD verified:` marker in the class body ⇒ full 9-step re-run per Rule 0012.1/0017.1; Steps 1-8 reset to `[ ]` and walked in this session.

- [ ] `CouplingPortAsynchronousTrafficShaper` — CouplingPortAbstractShaper — R23-11 markdown · Table F.36 (CP_TPS_SystemTemplate), p.2012 — commit 929cee708 (# Spec verified: R23-11, re-classified from XSD-only 2026-10-03 — Annex-F Table F.36 exists; Rule 0006 test rename) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit 929cee708) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 929cee708): prior 9-step pass completed; per-step evidence retained in git history at commit 929cee708.
  - drift R23-11 (2026-10-03, Group16 Task 11): prior row `[x]` (stamped 2026-10-02, commit d41997345) re-opened per Rule 0017.1 because it is a sibling of the unstamped `CouplingPortAbstractShaper`; the `# XSD verified: AUTOSAR_00052.xsd` marker is intentionally **retained** (not removed) and must still be present after this pass. 9b re-audit pending orchestrator/user confirmation before any re-stamp.
  - **9b re-audit result (2026-10-03):** content is **spec-correct** — member set/types/multiplicity/naming match both the XSD group and the Annex-F table (`committedBurstSize` Optional[PositiveInteger] 0..1, `committedInformationRate` Optional[PositiveInteger] 0..1, `trafficShaperGroup` → `trafficShaperGroupRef` Optional[RefType] `ref`); base `CouplingPortAbstractShaper` (Identifiable); class + attr docstrings = Notes verbatim; checklist single block before `__init__`, getter-first scalar pairs in source order, reader `[x]` on setters / writer `[x]` on getters, all rows `R23-11`; reader/writer coverage live via `readCouplingPortAsynchronousTrafficShaper`/`writeCouplingPortAsynchronousTrafficShaper` dispatched from `readCouplingPortFifoShaper`/`writeCouplingPortFifoShaper`. **Only drift = provenance**: the `# XSD verified:` stamp does **not** hold as an XSD-only claim (a markdown table exists); `# Spec:` line malformed. Marker left in place.
  - **9b DRIFT FINDING (2026-10-03) — the "XSD-only" premise is WRONG for this class.** R23-11 `AUTOSAR_CP_TPS_SystemTemplate.md` Annex F ("F Mentioned Class Tables") carries a full `Class` table for `CouplingPortAsynchronousTrafficShaper` (body L74351-74360; caption `Table F.36: CouplingPortAsynchronousTrafficShaper` L74349) with `Package`, `Note`, `Base`, `Aggregated by CouplingPortFifo.shaper`, and 3 `Attribute` rows (`committedBurstSize`/`committedInformationRate`/`trafficShaperGroup`). Per Rule 0002/0012.1 a class **with** a PDF/markdown table must use `# Spec verified: R23-11`, not `# XSD verified:`; repo precedent cites Annex-F tables (e.g. sibling `CouplingPortRoleEnum` in the same file → `Table F.38, p.2013`). The current `# Spec:` line is also malformed (leads with `AUTOSAR_CP_TPS_SystemTemplate (R23-11)` — a release token on a class with no main-body table). Content itself is spec-correct (see 9b audit). Marker left **unchanged** — re-stamp/classification is the orchestrator/user's decision.

- [ ] `CouplingPortCreditBasedShaper` — CouplingPortAbstractShaper — R23-11 markdown · Table F.37 (CP_TPS_SystemTemplate), p.2013 — commit 929cee708 (# Spec verified: R23-11, re-classified from XSD-only 2026-10-03 — Annex-F Table F.37 exists; Rule 0006 test rename) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit 929cee708) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 929cee708): prior 9-step pass completed; per-step evidence retained in git history at commit 929cee708.
  - drift R23-11 (2026-10-03, Group16 Task 11): prior row `[x]` (stamped 2026-10-02, commit c5cfd1dc4) re-opened per Rule 0017.1 because it is a sibling of the unstamped `CouplingPortAbstractShaper`; the `# XSD verified: AUTOSAR_00052.xsd` marker is intentionally **retained** (not removed) and must still be present after this pass. 9b re-audit pending orchestrator/user confirmation before any re-stamp.
  - **9b re-audit result (2026-10-03):** content is **spec-correct** — member set/types/multiplicity/naming match both the XSD group and the Annex-F table (`idleSlope`/`lowerBoundary`/`upperBoundary` all Optional[PositiveInteger] 0..1); base `CouplingPortAbstractShaper` (Identifiable); class + attr docstrings = Notes verbatim; checklist single block before `__init__`, getter-first scalar pairs in source order, reader `[x]` on setters / writer `[x]` on getters, all rows `R23-11`; reader/writer coverage live via `readCouplingPortCreditBasedShaper`/`writeCouplingPortCreditBasedShaper` dispatched from `readCouplingPortFifoShaper`/`writeCouplingPortFifoShaper`. **Only drift = provenance**: the `# XSD verified:` stamp does **not** hold as an XSD-only claim (a markdown table exists); `# Spec:` line malformed. Marker left in place.
  - **9b DRIFT FINDING (2026-10-03) — the "XSD-only" premise is WRONG for this class.** R23-11 `AUTOSAR_CP_TPS_SystemTemplate.md` Annex F ("F Mentioned Class Tables") carries a full `Class` table for `CouplingPortCreditBasedShaper` (body L74364-74373; caption `Table F.37: CouplingPortCreditBasedShaper` L74375) with `Package`, `Note`, `Base`, `Aggregated by CouplingPortFifo.shaper`, and 3 `Attribute` rows (`idleSlope`/`lowerBoundary`/`upperBoundary`). Per Rule 0002/0012.1 a class **with** a PDF/markdown table must use `# Spec verified: R23-11`, not `# XSD verified:`; repo precedent cites Annex-F tables (sibling `CouplingPortRoleEnum` → `Table F.38, p.2013`). The current `# Spec:` line is also malformed (release token + a PDF with no table). Content itself is spec-correct (see 9b audit). Marker left **unchanged** — re-stamp/classification is the orchestrator/user's decision.

- [ ] `MacMulticastGroup` — Identifiable — R23-11 markdown · Table 3.48 (CP_TPS_SystemTemplate), p.104 — commit 9ee3f1b66 (# Spec verified: R23-11, stamped 2026-10-05; 9b batch fix — marker only (class was already spec-faithful)) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit 9ee3f1b66) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 9ee3f1b66): Deviations — Rule 0014 tracker entry `## MacMulticastGroup` added (No deviations; records the 2026-10-03 reader typed-`MacAddressString` fix); Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-05** (batch review, user-approved); marker `# Spec verified: R23-11` written; commit 9ee3f1b66. 9a: per-class mirror + reader/writer tests green; ruff + black clean on all touched files; AST checklist==methods in source order.
  - commit: b1e4750b1 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — verbatim Note + macMulticastAddress; rw via readMacMulticastGroup complete

- [ ] `IPSecConfig` — ARObject — R23-11 markdown · Table 6.221 (CP_TPS_SystemTemplate), p.571 — commit d75eb10bf (# Spec verified: R23-11, stamped 2026-10-03) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit d75eb10bf) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit d75eb10bf): Deviations — minimal-class deviation resolved (see re-completion note); no tracker entries existed for this class; Verify (9a) + confirm (9b) — 9b CONFIRMED 2026-10-03 (user); marker `# Spec verified: R23-11` written. 9a: ruff + black clean on 7 touched files; 9393 passed on the SystemTemplate/parser/writer battery + both annotation gates; checklist==methods 5/5 in source order; full unit suite 17327 passed; integration 1 failed/10 passed — the 8 `*_SystemMapping.arxml` file_compare fixtures only, delta 0; both import orders + all `get_type_hints` pins resolve.
  - Rule 0001.6 shape fix at the 9b gate: `ipSecRule` is a `* aggr` whose child `IPSecRule` lists `Identifiable` in its spec `Base`, so the pair is `createIPSecRule(short_name)` + `getIPSecRules()` (dedupe by short name over the owning field list — plain `ARObject` aggregator, Rule 0004). The parser now calls `config.createIPSecRule(self.getShortName(child_element))` instead of constructing `IPSecRule(config, short_name)` + `addIPSecRule(rule)`; mirror/writer tests updated accordingly.
  - module: M2/AUTOSARTemplates/SystemTemplate/SecureCommunication.py (Rule 0007 relocation 2026-10-03; was Fibex/Fibex4Ethernet/EthernetTopology.py)
  - commit: 6c97ddc10 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — queue-row add-back 2026-09-28 (class synced in the same commit as Ipv4Configuration/NetworkEndpoint but the row was omitted from this queue; member type of NetworkEndpoint.ipSecConfig)
  - note (re-completion 2026-09-30): minimal-class deviation RESOLVED — TRAILING-CAPTION trap identified (markdown caption "Table 6.221: IPSecConfig" carries IPSecRule's body BELOW it; the real IPSecConfig body renders ABOVE the caption: Class header cell IPSecConfig, Base ARObject, Aggregated by NetworkEndpoint.ipSecConfig, attrs ipSecConfigProps ref 0..1 + ipSecRule aggr *). Added ipSecRules dedicated typed list + addIPSecRule/getIPSecRules; wired readIPSecConfig/writeIPSecConfig (XSD group IP-SEC-CONFIG L73645: IP-SEC-CONFIG-PROPS-REF → IP-SEC-RULES wrapper of unbounded IP-SEC-RULE); NetworkEndpoint read/write wiring at XSD position (after INFRASTRUCTURE-SERVICES, before NETWORK-ENDPOINT-ADDRESSES); cascade member classes synced in the same pass: IPSecRule (041bc7125), IPSecConfigProps (38cd00c06), 5 IPsec enums (28454d15e..07673b907) — IPSecConfigProps also got ARPackage.element dispatch + createIPSecConfigProps. Housing kept in EthernetTopology.py (consumer adjacency; SecureCommunication.py already imports EthernetTopology-side names — rehouse would cycle). Tests: test_IPSecConfig.py (model, 10), test_ipsec_config.py (parser 4 + writer 5)
  - note (Rule 0007 relocation 2026-10-03): the housing-kept-in-EthernetTopology decision above is superseded — the class now lives in SecureCommunication.py (user-approved; the cycle it feared does not exist because SecureCommunication imports nothing from EthernetTopology at runtime). Mirror test moved per Rule 0006 to tests/test_armodel/models/M2/AUTOSARTemplates/SystemTemplate/test_IPSecConfig.py; consumers re-pointed (arxml_parser.py, arxml_writer.py, parser/writer tests); EthernetTopology keeps a runtime `IPSecConfig` import for NetworkEndpoint.ipSecConfig and drops the now-unused `IPSecRule` (ruff F401). Steps 1-8 re-verified (members/base/Mult/Kind/Note unchanged vs Table 6.221, incl. the trailing-caption trap; docstrings diffed verbatim 7/7). 9a green: 9389 targeted + 4 annotation-gate + 17327 full-unit passed; ruff/black clean; checklist==methods set+order pass; integration 1 failed/10 passed = the 8 known pre-existing `*_SystemMapping.arxml` file_compare fixtures (no fixture carries IP-SEC-CONFIG). Step 9 stays `[ ]` pending 9b (no stamp, no commit).

- [ ] `NetworkEndpoint` — Identifiable — R23-11 markdown · Table 6.134 (CP_TPS_SystemTemplate), p.463 — commit 84587c11f (# Spec verified: R23-11, stamped 2026-10-03; Rule 0001.7 FQDN reader/writer gap closed, stale checklist rows fixed, Rule 0006 mirror gap closed) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit 84587c11f) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 84587c11f): Deviations — none; `## NetworkEndpoint` entry added to `docs/examples/method_deviation_by_class.md` (no field/type/naming/missing deviation); Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-03** (user); marker `# Spec verified: R23-11` written. 9a re-verified independently by the orchestrator: mirror + reader `test_network_endpoint.py` + writer `test_network_endpoint.py` + `test_member_annotations.py` 21 passed; full unit suite 17341 passed; `ruff check` + `black --check` clean on all 6 touched `.py` files; set-based checklist==methods 11/11 in source order (all methods tested); integration 1 failed / 10 passed = the 8 known pre-existing `*_SystemMapping*.arxml` `file_compare` fixtures only (delta 0); `armodel.NetworkEndpoint` resolves. FQDN now round-trips (`getFullyQualifiedDomainName().getValue()`), `NETWORK-ENDPOINT-ADDRESSES` None/empty-wrapper case covered. No deviations. Report-only: `MAC-MULTICAST-CONFIGURATION` dispatch still absent — `MacMulticastConfiguration` is a `pass` stub queued in Group32 (its own sync item); `p.463` not re-verified via `pdf_page.py` (venv lacks `pypdf`) but matches the plan + prior `# Spec:` line.
  - commit: 6c97ddc10 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — verbatim Note + 5 attr notes; Step 8 deviation: ipSecConfig AGGR RW UNWIRED (IPSecConfig created minimal — ipSecRule aggr omitted, member classes IPSecRule/IPSecConfigProps not modeled, would cascade into SecureCommunication family) — flagged for user
  - note (re-sync 2026-10-03; no `# Spec verified:` marker ⇒ full 9-step re-run, Group16 Task 4): Step 1 re-extracted Table 6.134 — `Class` header confirmed (not Enumeration), Base `ARObject , Identifiable , MultilanguageReferrable , Referrable` → `Identifiable`, `__init__(self, parent, short_name)`; 5 attrs in displayed order: fullyQualifiedDomainName (String, 0..1, attr), infrastructureServices (InfrastructureServices, 0..1, aggr), ipSecConfig (IPSecConfig, 0..1, aggr), networkEndpointAddress (NetworkEndpointAddress, *, aggr), priority (PositiveInteger, 0..1, attr); p.463 unchanged. Defects confirmed: (a) Rule 0001.7 — `FULLY-QUALIFIED-DOMAIN-NAME` absent from parser+writer (XSD group `NETWORK-ENDPOINT` L84073, `sequenceOffset` FIRST — before INFRASTRUCTURE-SERVICES); (b) stale checklist rows `getIpSecConfig`/`setIpSecConfig` `[—] reader/writer` although helpers wire `IP-SEC-CONFIG` (parser L9877-9881, writer L9927-9929); (c) Rule 0006 — `getNetworkEndpointAddresses` never asserted in mirror test. Also found: the `networkEndpointAddress` pair is getter-first but must be mutator-first (Rule 0001.11), and the `Tags: xml.namePlural=…` tail on that Note must be dropped (Rule 0012.2.5.2).

- [ ] `VlanConfig` — Identifiable — R23-11 markdown · Table 3.50 (CP_TPS_SystemTemplate), p.106 — commit eb32bcdee (# Spec verified: R23-11, stamped 2026-10-05; 9b batch fix — checklist rebuilt out of `__init__`; `readIdentifiable` added (writer already had `writeIdentifiable`)) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit eb32bcdee) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit eb32bcdee): Deviations — see feat note above; Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-05** (batch review, user-approved); marker `# Spec verified: R23-11` written; commit eb32bcdee. 9a: per-class mirror + reader/writer tests green; ruff + black clean on all touched files; AST checklist==methods in source order.
  - commit: b1e4750b1 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — verbatim Note + vlanIdentifier; rw via readEthernetPhysicalChannelVlan complete

- [ ] `Ipv4Configuration` — NetworkEndpointAddress — R23-11 markdown · Table 6.136 (CP_TPS_SystemTemplate), p.465 — commit dcebacccb (# Spec verified: R23-11, stamped 2026-10-03; Rule 0006 dns getter coverage added, Rule 0001.11 pair reordered, Rule 0013.2 reader retyped to Ip4AddressString/Ipv4AddressSourceEnum) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit dcebacccb) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit dcebacccb): Deviations — none; `## Ipv4Configuration` "No deviations" entry added to `docs/examples/method_deviation_by_class.md`. Report-only: sibling `Ipv6Configuration` reads its `Ip6AddressString` fields through the generic literal reader (Rule 0013.2, own sync item); Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-03** (user); marker `# Spec verified: R23-11` written. 9a re-verified independently by the orchestrator: mirror 5 + touched parser/writer `test_network_endpoint_address.py` 5 + `test_member_annotations.py` 3 = 13 passed; full unit suite 17370 passed; ruff + black clean; checklist==methods 17/17 in source order (all tested); integration 1 failed / 10 passed = the 8 known pre-existing `*_SystemMapping*.arxml` `file_compare` fixtures only (delta 0). Report-only: sibling `Ipv6Configuration` generic literal reader (Rule 0013.2, own sync item).
  - commit: 6c97ddc10 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — verbatim Note + 8 attr notes; ipv4AddressSource now typed Ipv4AddressSourceEnum; ctor no-arg (NetworkEndpointAddress chain)
  - re-sync 2026-10-03 (Group16 Task 8): Steps 1-8 reset to `[ ]` and walked in this session. Defects: Rule 0006 — mirror test calls `addDnsServerAddress` but never asserts `getDnsServerAddresses()`; Rule 0001.11 — the `dnsServerAddress` list pair is getter-first (`getDnsServerAddresses` before `addDnsServerAddress`) instead of mutator-first; Rule 0013.2/0001.3 — reader `getIpv4Configuration` stores plain `ARLiteral` for the spec `Ip4AddressString` fields (defaultGateway/ipv4Address/networkMask/dns items) and for `ipv4AddressSource` (never wrapped into `Ipv4AddressSourceEnum`), unlike the `Ipv6Configuration` sibling and the `readIpv4Rule` pattern; `# Spec:` carries a stale ` (R23-11)` suffix; dnsServerAddress docstrings carry the `Tags:` tail.
  - Step 1 finding: own Table 6.136, p.465 (pypdf absent → page from existing `# Spec:` line + plan interface); `Class` header confirmed (not Enumeration); Base `ARObject , NetworkEndpointAddress` → most-derived `NetworkEndpointAddress`, `__init__(self)` no-arg; 8 attrs displayed order = assignmentPriority/defaultGateway/dnsServerAddress/ipAddressKeepBehavior/ipv4Address/ipv4AddressSource/networkMask/ttl — quotas: 7×`0..1` (Optional) + 1×`*` (List). Member order matches; only the dns accessor-pair order is wrong.
  - Step 9a evidence (2026-10-03, 9b pending): mirror `test_Ipv4Configuration.py` 5 passed; touched parser + writer `test_network_endpoint_address.py` 5 passed (2 + 3); `test_member_annotations.py` 3 passed (13 combined); relevant battery (SystemTemplate models + parser/ + writer/) 9432 passed; `ruff check` + `black --check` clean on all 5 touched `.py` files; set-based checklist==methods 17/17 in source order (all methods tested); `# Spec:` = `AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.136, p.465`, NO `# Spec verified:`/`# XSD verified:` marker in the class block; Rule 0008 spacing clean; integration 125/133 passed, 8 failed = the known pre-existing `*_SystemMapping.arxml` `file_compare` fixtures only (delta 0).

- [ ] `GenericTp` — TransportProtocolConfiguration — R23-11 markdown · Table 6.126 (CP_TPS_SystemTemplate), p.459 — commit 627b5c3a9 (# Spec verified: R23-11, stamped 2026-10-05; 9b batch fix — checklist rebuilt out of `__init__`; `readARObject`/`writeARObject` added) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit 627b5c3a9) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 627b5c3a9): Deviations — see feat note above; Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-05** (batch review, user-approved); marker `# Spec verified: R23-11` written; commit 627b5c3a9. 9a: per-class mirror + reader/writer tests green; ruff + black clean on all touched files; AST checklist==methods in source order.
  - commit: 26c26b088 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — verbatim Note + 2 attr notes; ctor kept no-arg (TransportProtocolConfiguration family contract)

- [ ] `TcpTp` — TcpUdpConfig — R23-11 markdown · Table 6.129 (CP_TPS_SystemTemplate), p.460 — commit c59e3404d (# Spec verified: R23-11, stamped 2026-10-05; 9b batch fix — 16 accessor checklist rows relocated out of `__init__`; `readARObject`/`writeARObject` added) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit c59e3404d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit c59e3404d): Deviations — see feat note above; Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-05** (batch review, user-approved); marker `# Spec verified: R23-11` written; commit c59e3404d. 9a: per-class mirror + reader/writer tests green; ruff + black clean on all touched files; AST checklist==methods in source order.
  - commit: 26c26b088 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — verbatim Note + 8 attr notes; NEW rw coverage RECEIVE-WINDOW-MIN + TCP-RETRANSMISSION-TIMEOUT (XSD order verified); ctor no-arg

- [ ] `UdpTp` — TcpUdpConfig — R23-11 markdown · Table 6.128 (CP_TPS_SystemTemplate), p.459 — commit 5336dd0ea (# Spec verified: R23-11, stamped 2026-10-05; 9b batch fix — checklist rebuilt out of `__init__`; `readARObject`/`writeARObject` added) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit 5336dd0ea) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 5336dd0ea): Deviations — see feat note above; Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-05** (batch review, user-approved); marker `# Spec verified: R23-11` written; commit 5336dd0ea. 9a: per-class mirror + reader/writer tests green; ruff + black clean on all touched files; AST checklist==methods in source order.
  - commit: 26c26b088 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — verbatim Note + udpTpPort aggr; ctor no-arg

- [ ] `PduCollectionSemanticsEnum` — AREnum — R23-11 markdown · Table 6.165 (CP_TPS_SystemTemplate), p.490 — commit 5d4adec22 (# Spec verified: R23-11, stamped 2026-10-05; 9b batch fix — `# Spec:` release suffix dropped) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit 5d4adec22) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 5d4adec22): Deviations — see feat note above (literals lastIsBest/queued; mirror test test_PduCollectionSemanticsEnum.py); Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-05** (batch review, user-approved); marker `# Spec verified: R23-11` written; commit 5d4adec22. 9a: per-class mirror + reader/writer tests green; ruff + black clean on all touched files; AST checklist==methods in source order.
  - commit: 4b7c8dc79 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — queue-row add-back 2026-09-28 (class synced in the same commit as SocketConnectionIpduIdentifier/SocketConnectionBundle but the row was omitted from this queue; member type of SocketConnectionIpduIdentifier.pduCollectionSemantics — its row notes "pduCollectionSemantics/Trigger now typed enums") — class body carries `# Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.165, p.490` checklist, NO `# Spec verified:` yet; sibling PduCollectionTriggerEnum (Table 6.41) is stamped
  - [—] Step 5 — N/A standalone enum
  - [—] Step 6 — N/A standalone enum

- [ ] `SocketConnectionIpduIdentifier` — ARObject — R4.3.1 markdown · Table 6.122 (TPS_SystemTemplate), p.321 — commit c02cad3bb (# Spec verified: R4.3.1, stamped 2026-10-03; Rule 0006 test rename, Rule 0001.4 routingGroup add-mutator, full R4.3.1 re-run)
  - commit: 4b7c8dc79 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — R4.3.1 sync: verbatim Note + 6 attrs; FABRICATED PduRef member + PDU-REF parser/writer lines REMOVED (element absent from BOTH XSDs — Rule 0001.3/0014); pduCollectionSemantics/Trigger now typed enums (reader wires literals → enum instances)
  - re-sync 2026-10-03 (Group16 Task 9; no marker ⇒ full 9-step re-run): Steps 1-8 reset to `[ ]` and walked in this session. Defects: Rule 0006 — mirror test file misnamed `test_SocketConnectionIpduIdentifier2.py`; Rule 0001.4/0001.6 — `routingGroup` (`* ref`) modelled with `setRoutingGroupRefs(List)` instead of the plural getter + `addXxx` mutator.
  - Step 1 finding: own Table 6.122, p.321 (pypdf absent → page from plan + existing `# Spec:` line); `Class` header confirmed (not Enumeration); Package `…::Fibex4Ethernet::Ethernet Communication` → EthernetCommunication.py; Base `ARObject` → `__init__(self)`; 6 attrs displayed order = headerId (PositiveInteger, 0..1, attr), pduCollectionPduTimeout (TimeValue, 0..1, attr), pduCollectionSemantics (PduCollectionSemanticsEnum, 0..1, attr), pduCollectionTrigger (PduCollectionTriggerEnum, 0..1, attr), pduTriggering (PduTriggering, 0..1, ref → pduTriggeringRef), routingGroup (SoAdRoutingGroup, `*`, ref → routingGroupRefs). XSD group SOCKET-CONNECTION-IPDU-IDENTIFIER (00052.xsd L108375) sequenceOrder = HEADER-ID, PDU-COLLECTION-PDU-TIMEOUT, PDU-COLLECTION-SEMANTICS, PDU-COLLECTION-TRIGGER, PDU-REF (atp.Status=removed → not modeled), PDU-TRIGGERING-REF, ROUTING-GROUP-REFS wrapper of unbounded ROUTING-GROUP-REF. `# Spec:` carries a stale `R4.3.1/…(R4.3.1)` shape to normalise.
  - [ ] Step 1 — Sync members & description from spec — see finding bullet above
  - [x] Step 2 — Write model class unit test (Red) — `git mv test_SocketConnectionIpduIdentifier2.py → test_SocketConnectionIpduIdentifier.py`; routing-group assertions rewritten to `addRoutingGroupRef`; RED 1 failed / 3 passed (`AttributeError: no addRoutingGroupRef`)
  - [x] Step 3 — Implement model class (Green) — `setRoutingGroupRefs(List)` → `addRoutingGroupRef(value)` (mutator-first, Rule 0001.4/0001.11); legacy `test_EthernetCommunication.py` consumer updated; mirror 4 passed
  - [x] Step 4 — Sync docstrings (wipe + rewrite) — class Note + 12 accessor docstrings + 6 inline comments diffed verbatim vs R4.3.1 Table 6.122 `Note` cells (clean); `__init__` has no docstring; no legacy rows inside `__init__`
  - [x] Step 5 — Write reader/writer round-trip test (Red) — parser `test_getSocketConnectionIpduIdentifier_reads_all_fields` + empty case; writer routing-group wrapper + no-wrapper cases; live SoAdConfig→SocketConnectionBundle round-trip updated (`addRoutingGroupRef` ×2) + no-routing-group case; RED 3 parser tests failed (`setRoutingGroupRefs` AttributeError)
  - [x] Step 6 — Update parser & writer (Green) — `getSocketConnectionIpduIdentifier` now loops `identifier.addRoutingGroupRef(ref)` over ROUTING-GROUP-REFS/ROUTING-GROUP-REF; writer unchanged (own path = `setSocketConnectionIpduIdentifier` L9954); no chained mutators; 454 passed
  - [x] Step 7 — Update checklist comment — single 6-col block at TOP, 13 rows source order (`addRoutingGroupRef` before `getRoutingGroupRefs`), every row `R4.3.1`; `# Spec:` normalised to `AUTOSAR_TPS_SystemTemplate.pdf (R4.3.1), Table 6.122, p.321` (dropped `R4.3.1/` prefix + trailing `(R4.3.1)`); NO marker
  - [x] Step 8 — Deviations — no deviation (all 6 Table 6.122 attrs modeled, types/multiplicity match; `PDU-REF` is `atp.Status="removed"` → not modeled). `## SocketConnectionIpduIdentifier` "No deviations" entry appended to `docs/examples/method_deviation_by_class.md`. Report-only (other classes, untouched): module header comment L5-8 cites stale R4.3.1 table ids for sibling classes (IPv6ExtHeaderFilterList/TcpOptionFilterSet/TcpOptionFilterList listed as 6.129/6.130/6.131; their R23-11 ids are 6.121/6.122/6.123); `SocketConnectionBundle.serverPortRef` is `Optional[RefType]` for spec `Mult 1` (Task 10 row); the parser test fixture for `getSocketConnectionIpduIdentifier` still contains a `<PDU-REF>` element (ignored by the reader — cosmetic).
  - [x] Step 9 — Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-03** (user); marker `# Spec verified: R4.3.1` written. 9a re-verified independently by the orchestrator: mirror + `test_EthernetCommunication.py` + parser + 2 writer + `test_member_annotations.py` 468 passed; full unit suite 17375 passed; ruff + black clean; checklist==methods 13/13 in source order (all tested); no lingering `setRoutingGroupRefs` callers; integration 1 failed / 10 passed = the 8 known pre-existing `*_SystemMapping*.arxml` `file_compare` fixtures only (delta 0). Report-only: module header stale table ids; sibling `SocketConnectionBundle.serverPortRef` (Task 10).

- [ ] `SocketConnectionBundle` — Referrable — R4.3.1 markdown · Table 6.118 (TPS_SystemTemplate), p.316 — commit 01f37f105 (# Spec verified: R4.3.1, stamped 2026-10-03; Rule 0006 test rename, Rule 0001.11 pair reorder, Rule 0013.1 readReferrable gap fixed, Rule 0020 VariationPointCapable implemented) — **versions drift re-sync queued per issue #1215** (prior R4.3.1 sync (commit 01f37f105) kept as audit trail; previous stamp `# Spec verified: R4.3.1` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 01f37f105): Deviations — accepted `serverPortRef` row recorded + `## SocketConnectionBundle` entry in docs/examples/method_deviation_by_class.md. Report-only: module header stale sibling table ids. **Rule 0020 (VariationPointCapable): IMPLEMENTED at the 9b gate (user-approved)** — the class is VP-capable (markdown L7342 `Stereotypes: atpVariation`; XSD L77914 `VARIATION-POINT`, `sequenceOffset=10000` LAST); now `class SocketConnectionBundle(Referrable, VariationPointCapable)` + explicit `readVariationPointCapable`/`writeVariationPointCapable` calls (the non-`Identifiable` base helpers don't gate VP); no variationPoint checklist rows, mixin annotation line instead; Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-03** (user; approved implementing Rule 0020); marker `# Spec verified: R4.3.1` written. 9a re-verified independently by the orchestrator after the Rule 0020 implementation: full unit suite **17383 passed** (+3 new VP tests); ruff + black clean on all 6 touched `.py` files; set-based checklist==methods 15/15 in source order, bases `[Referrable, VariationPointCapable]`, marker present post-stamp; `VARIATION-POINT` round-trips and is written LAST (sequenceOffset 10000); integration 1 failed / 10 passed = the 8 known pre-existing `*_SystemMapping*.arxml` `file_compare` fixtures only (delta 0). Report-only: module header stale table ids.
  - commit: 4b7c8dc79 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — R4.3.1 sync: verbatim Note + 7 attrs; parser populates pdus via addPdu (Rule 0013); ctor (parent, short_name) per Referrable
  - re-sync 2026-10-03 (Group16 Task 10; no `# Spec verified:` marker ⇒ full 9-step re-run). Steps 1-8 reset to `[ ]` and walked in this session. Defects: Rule 0001.11 — list pairs getter-first (`getBundledConnections` before `addBundledConnection`, `getPdus` before `addPdu`); Rule 0006 — mirror test file misnamed `test_SocketConnectionBundle2.py`; `# Spec:` line shape to normalise; Rule 0001.4 `serverPortRef` `Optional[RefType]` for spec `Mult 1` → accepted deviation (user-confirmed 2026-10-03).
  - Step 1 finding: own Table 6.118, p.316 (pypdf absent → page from plan + existing `# Spec:` line); `Class` header confirmed (not Enumeration); Package `…::Fibex4Ethernet::Ethernet Communication` → EthernetCommunication.py; Base `ARObject, Referrable` → most-derived `Referrable`, `__init__(self, parent, short_name)`; 7 attrs displayed order = bundledConnection (SocketConnection, `1..*`, aggr), differentiatedServiceField (PositiveInteger, `0..1`, attr), flowLabel (PositiveInteger, `0..1`, attr), pathMtuDiscoveryEnabled (Boolean, `0..1`, attr), pdu (SocketConnectionIpduIdentifier, `*`, aggr), serverPort (SocketAddress, `1`, ref → serverPortRef), udpChecksumHandling (UdpChecksumCalculationEnum, `0..1`, attr). Source attrs/base/docstrings/quotas match; only the two list pairs' order is wrong.
  - Step 9a evidence (2026-10-03, 9b pending): mirror `test_SocketConnectionBundle.py` 5 passed; sibling `test_EthernetCommunication.py` + touched parser `test_arxml_parser_network_handlers.py` + writer `test_so_ad_config.py` + `test_member_annotations.py` = 301 passed; relevant battery (SystemTemplate models + parser/ + writer/) 9442 passed; full unit suite 17380 passed; ruff + black clean on all 6 touched `.py` files; set-based checklist==methods 15/15 in source order (all tested), `# Spec:` correct, NO `# Spec verified:`/`# XSD verified:` marker; `armodel.SocketConnectionBundle` resolves + `get_type_hints` pins + both import orders OK; integration 1 failed / 10 passed = the known 8 pre-existing `*_SystemMapping.arxml` `file_compare` fixtures (125/133 file passes, delta 0). NO marker written; tree left dirty.

- [ ] `RequestResponseDelay` — ARObject — R23-11 markdown · Table 6.171 (CP_TPS_SystemTemplate), p.515 — commit 1c556f35b (# Spec verified: R23-11, stamped 2026-10-05; 9b batch fix — `# Spec:` suffix dropped; `readARObject`/`writeARObject` added) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit 1c556f35b) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 1c556f35b): Deviations — see feat note above; Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-05** (batch review, user-approved); marker `# Spec verified: R23-11` written; commit 1c556f35b. 9a: per-class mirror + reader/writer tests green; ruff + black clean on all touched files; AST checklist==methods in source order.
  - commit: d7240be74 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — verbatim Note + maxValue/minValue; rw via getRequestResponseDelay complete

- [ ] `SdServerConfig` — ARObject — R4.3.1 markdown · Table 6.171 (TPS_SystemTemplate), p.355 — commit f509df9d9 (# Spec verified: R4.3.1, stamped 2026-10-03) — **versions drift re-sync queued per issue #1215** (prior R4.3.1 sync (commit f509df9d9) kept as audit trail; previous stamp `# Spec verified: R4.3.1` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit f509df9d9): Deviations — see feat note above; Verify (9a) + confirm (9b) — 9b CONFIRMED 2026-10-03 (user); marker `# Spec verified: R4.3.1` written. 9a re-run 2026-10-03 on the relocated class (mirror 14 passed; reader 4 + writer 8 passed; 902 passed on the touched + sibling battery; ruff/black clean); 9b deferred to batch confirmation (user instruction)
  - commit: d7240be74 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — R4.3.1 sync: verbatim Note + 7 attrs; setCapabilityRecords replaced by addCapabilityRecord (aggr * mutator per Rule 0013); reader already used addCapabilityRecord
  - module: M2/AUTOSARTemplates/SystemTemplate/Fibex/Fibex4Ethernet/EthernetTopology.py (relocated 2026-10-03, Rule 0007)
  - re-pass 2026-10-03: full 9-step re-run for this class (steps 1-8 walked; Step 9 stays `[ ]` pending 9b). Rule 0007 relocation `ServiceInstances.py` → `EthernetTopology.py` (placed immediately before `SdClientConfig`), all consumers re-pointed (parser L1034, writer L929, `test_SdServerConfig.py`, `test_ServiceInstances.py`, `test_event_handler.py`, `test_writer_frame_channel.py`); `SdServerConfig` added to `ServiceInstances.py`'s bottom cycle-breaker import for the `EventHandler`/`ProvidedServiceInstance` annotations; both import orders + `armodel.SdServerConfig` resolve. Reader/writer gap closed: `capabilityRecord` (`* aggr`) now read via `getTagWithOptionalValues` → `addCapabilityRecord` and written via `setTagWithOptionalValues`, in XSD `sequenceOffset` order (parser L10230-10231, writer L10235). All class/method docstrings + `__init__` member comments wiped and rewritten from the R4.3.1 markdown `Note` cells (22/22 diff clean). `# Spec:` normalised to `AUTOSAR_TPS_SystemTemplate.pdf (R4.3.1), Table 6.171, p.355`; NO marker (9b gate). Accepted deviation: `ttl` `Optional[PositiveInteger]` kept per user decision (PDF Mult 1) — recorded in `docs/examples/method_deviation_by_class.md`.
  - closed at the 9b gate (this class's own compliance): (1) the helper now calls `readARObject`/`writeARObject`, so the `AR:AR-OBJECT` `S`/`T` attributes round-trip again (parser L10230 / writer L10235), pinned by `test_round_trip_preserves_arobject_checksum_and_timestamp`; (2) the `capabilityRecord` pair is now mutator-first (`addCapabilityRecord` → `getCapabilityRecords`) in both source and checklist per Rule 0001.11. Still open in *other* classes (reported, untouched): `ProvidedServiceInstance.getSdServerConfig`/`setSdServerConfig` are untyped accessors (Rule 0001.3) — a `ProvidedServiceInstance`-sync item.

- [ ] `TcpOptionFilterList` — Identifiable — R23-11 markdown · Table 6.123 (CP_TPS_SystemTemplate), p.457 — commit fd1186285 (# Spec verified: R23-11, stamped 2026-10-03; Rule 0003 quoted annotation removed, Rule 0001.11 pair reordered, reader upgraded to spec-typed PositiveInteger list) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit fd1186285) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit fd1186285): Deviations — none; `## TcpOptionFilterList` "No deviations" entry appended to docs/examples/method_deviation_by_class.md. Report-only (other classes, untouched): sibling `TcpOptionFilterSet` (Table 6.122) is spec-faithful but unstamped — its own Group16 row is still `[ ]`; the `ALLOWED-TCP-OPTIONS-REF` elements (XSD L107874/L108083) belong to `SocketAddress`/`SocketConnection`, not this class.; Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-03** (user); marker `# Spec verified: R23-11` written. 9a re-verified independently by the orchestrator: mirror + new parser `test_tcp_option_filter_list.py` + new writer `test_tcp_option_filter_list.py` + annotation gate 18 passed; full unit suite 17367 passed; ruff + black clean; checklist==methods 3/3 in source order (all tested); integration 1 failed / 10 passed = the 8 known pre-existing `*_SystemMapping*.arxml` `file_compare` fixtures only (delta 0). Report-only: sibling `TcpOptionFilterSet` spec-faithful but unstamped (own queue row).
  - commit: 2d5b3256b (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — prior R4.3.1 sync upgraded to R23-11 (Rule 0016.3 — class HAS R23-11 Table 6.123): Note "White list..." → "Permitted list..."
  - re-sync 2026-10-03 (Group16 Task 7): steps 1-8 reset to `[ ]` and walked in this session — defects: Rule 0003 quoted return annotation, Rule 0001.11 list pair getter-first, Rule 0001.7 reader/writer wiring to re-confirm.
  - Step 1 finding: own Table 6.123, p.457 (pypdf absent → page from existing `# Spec:` line + plan interface); `Class` header confirmed (not Enumeration); `Aggregated by TcpOptionFilterSet.tcpOptionFilterList`; Base `ARObject , Identifiable , MultilanguageReferrable , Referrable` → most-derived `Identifiable`, `__init__(self, parent, short_name)`; 1 attr `allowedTcpOption` (PositiveInteger, `*`, attr) Note "TCP option kind allowed by this filter."; class Note "Permitted list for the filtering of TCP options." Caption/body verified: body L12076-12083 carries Class `TcpOptionFilterList` under caption "Table 6.123" L12074. XSD group `TCP-OPTION-FILTER-LIST` L120400-120419 confirms ALLOWED-TCP-OPTIONS wrapper of unbounded AR:POSITIVE-INTEGER ALLOWED-TCP-OPTION items.
  - Step 9a evidence (2026-10-03, 9b pending): mirror 7 passed; new parser + new writer + existing writer-set 10 passed; annotation + PEP-563 gates 4 passed; relevant battery (SystemTemplate models + parser/ + writer/) 9429 passed; full unit suite 17367 passed; ruff + black clean on 6 touched `.py` files; checklist==methods 3/3 in source order (all tested); integration 1 failed / 10 passed = the 8 known pre-existing `*_SystemMapping.arxml` `file_compare` fixtures only (delta 0); NO `# Spec verified:` marker written.

- [ ] `TcpOptionFilterSet` — ARElement — R23-11 markdown · Table 6.122 (CP_TPS_SystemTemplate), p.457 — commit 4b1494b6d (# Spec verified: R23-11, stamped 2026-10-05; 9b batch fix — class-docstring `Tags: atp.recommendedPackage=…` tail dropped (Rule 0012.2.5.2); `# Spec:` suffix dropped) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit 4b1494b6d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 4b1494b6d): Deviations — see feat note above; Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-05** (batch review, user-approved); marker `# Spec verified: R23-11` written; commit 4b1494b6d. 9a: per-class mirror + reader/writer tests green; ruff + black clean on all touched files; AST checklist==methods in source order.
  - commit: 2d5b3256b (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist) — prior R4.3.1 sync upgraded to R23-11: member notes "white lists" → "permitted lists"

- [ ] `IPv6ExtHeaderFilterList` — Identifiable — R23-11 markdown · Table 6.121 (CP_TPS_SystemTemplate), p.456 — commit d8127416a (# Spec verified: R23-11, stamped 2026-10-03; Rule 0001.7 wrapper-list reader/writer added, Rule 0003 quoted annotation removed) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit d8127416a) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit d8127416a): Deviations — none; `## IPv6ExtHeaderFilterList` "No deviations" entry added to docs/examples/method_deviation_by_class.md. Report-only: `IPv6ExtHeaderFilterSet` (spec Aggregated-by parent) is a `pass` stub in ARPackage.py L9695 with no parser/writer handler (own sync); sibling `TcpOptionFilterList` accessor pair is getter-first (Rule 0001.11, Task 7); Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-03** (user); marker `# Spec verified: R23-11` written. 9a re-verified independently by the orchestrator: mirror + new parser `test_ipv6_ext_header_filter_list.py` + new writer `test_ipv6_ext_header_filter_list.py` + annotation/PEP-563 gates 16 passed; full unit suite 17356 passed; ruff + black clean on 6 touched `.py` files; checklist==methods 3/3 in source order (all tested); integration 1 failed / 10 passed = the 8 known pre-existing `*_SystemMapping*.arxml` `file_compare` fixtures only (delta 0). Report-only: `IPv6ExtHeaderFilterSet` aggregator is a `pass` stub (own sync); sibling `TcpOptionFilterList` getter-first (Rule 0001.11, Task 7).
  - commit: 2d5b3256b (prior R4.3.1→R23-11 upgrade) — re-sync 2026-10-03 (Group16 Task 6): prior "reader/writer N/A (ref target via ALLOWED-I-PV-6-EXT-HEADERS-REF)" claim was WRONG — the R23-11 table lists allowedIPv6ExtHeader as an `attr`, and XSD 00052 L66606 defines group I-PV-6-EXT-HEADER-FILTER-LIST with its own ALLOWED-I-PV-6-EXT-HEADERS wrapper of unbounded ALLOWED-I-PV-6-EXT-HEADER (AR:POSITIVE-INTEGER) items; the …-REF element (L107861) belongs to SocketAddress. Also Rule 0003 quoted return annotation. Steps 1-8 reset to `[ ]` and walked in this session.

- [ ] `TimeSynchronization` — ARObject — R23-11 markdown · Table 6.145 (CP_TPS_SystemTemplate), p.469 — commit f4a1df5bc (# Spec verified: R23-11, stamped 2026-10-03; Rule 0001.6 factory shape for the `Referrable` `timeSyncServer` child, malformed checklist rebuilt, stale suffix + parser call site fixed) — **versions drift re-sync queued per issue #1215** (prior R23-11 sync (commit f4a1df5bc) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit f4a1df5bc): Deviations — none. `## TimeSynchronization` "No deviations" entry appended to `docs/examples/method_deviation_by_class.md` (PDF `AUTOSAR_CP_TPS_SystemTemplate.pdf`, page 469, Table 6.145, Package `M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::EthernetTopology`, Source `EthernetTopology.py`; single-row table + `**Note:**` recording the re-sync 2026-10-03 (Group16 Task 13), the Rule 0001.6 `timeSyncServer` `set`/`get` → `createTimeSyncServer`/`getTimeSyncServer` fix (child Base `ARObject , Referrable`, Table 6.147), the malformed-checklist rebuild, the stale ` (R23-11)` suffix drop, the parser `setTimeSyncServer` call-site update + F401 import removal, and the verbatim docstring wipe+rewrite; no open deviation, marker withheld pending 9b). No Rule 0001.10 report-only item: the referenced classes `TimeSyncClientConfiguration` (Table 6.146), `TimeSyncServerConfiguration` (Table 6.147), `TimeSyncTechnologyEnum` and `OrderedMaster` all already carry `# Spec verified: R23-11`; Verify (9a) + confirm (9b) — **9b CONFIRMED 2026-10-03** (user); marker `# Spec verified: R23-11` written. 9a re-verified independently by the orchestrator: mirror `test_TimeSynchronization.py` 7 + parser `test_time_sync_server_configuration.py` 5 + writer `test_time_sync_server_configuration.py` 6 + the 4th call-site test `test_EthernetTopology.py::Test_Fibex4EthernetNetworkEndpoint::test_TimeSynchronization` = **19 passed**; `test_member_annotations.py` + `test_pep563_annotations.py` **4 passe … (full per-step evidence retained at commit f4a1df5bc)
  - re-sync 2026-10-03 (Group16 Task 13; no `# Spec verified:` marker ⇒ full 9-step re-run): prior "steps 1-8" claim was false — Rule 0001.6 `timeSyncServer` uses `set`/`get` for a `Referrable` child (`TimeSyncServerConfiguration` Base `ARObject , Referrable`, Table 6.147) where `createTimeSyncServer(short_name)` is required; malformed checklist (accessor rows scattered inside `__init__`); stale ` (R23-11)` suffix on `# Spec:`. Steps 1-8 reset to `[ ]` and walked in this session.
  - Step 1 finding: own Table 6.145, p.469 (pypdf absent → page kept from existing `# Spec:` line + plan); `Class` header confirmed (not Enumeration); Package `M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::EthernetTopology`; Aggregated by `InfrastructureServices.timeSynchronization`; Base `ARObject` → `__init__(self)`; 2 attrs displayed order = timeSyncClient (TimeSyncClientConfiguration, 0..1, aggr), timeSyncServer (TimeSyncServerConfiguration, 0..1, aggr). Child bases: TimeSyncClientConfiguration = `ARObject` (Table 6.146 ⇒ `set`/`get` correct, unchanged); TimeSyncServerConfiguration = `ARObject , Referrable` (Table 6.147 ⇒ `create`/`get` required). Both Notes: "Configuration of the time synchronisation client." / "…server.".
