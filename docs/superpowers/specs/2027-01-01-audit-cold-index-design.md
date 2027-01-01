# Audit cold-cache markdown index design

**Status:** Proposed — awaiting review before implementation.  
**Scope:** `.agents/skills/sync-autosar-class/audit_class.py` and its colocated tests only.

## Problem

A cold, single-class audit currently takes about 52 seconds. Several corpus-wide indexes independently open and parse the same 102 AUTOSAR markdown files (about 909 MB): `_spec_tables()` extracts table captions, `_spec_package_rows()` extracts `Package` rows, and `_spec_base_rows()` extracts `Base` rows. The indexes are needed by separate audit checks, but they share the same source documents and table-attribution work. A script edit invalidates their persisted cache together, so this cost recurs after audit-script changes.

## Goal and acceptance

Build the caption, Package and Base indexes from each markdown file in one shared per-file extraction pass, while preserving the public helper functions and their exact results.

Acceptance criteria:

1. On the existing and synthetic corpora, new index results equal the current caption, Package and Base results, including page-split fragments, repeated captions, table IDs that repeat across documents, tables whose captions follow their bodies, declarations split from Package rows, no-Base tables, and acronym/stereotype captions.
2. A markdown file is read once to build these three indexes in a cold process. Index assembly must not re-open each document separately for each index.
3. Per-file cache invalidation rebuilds only changed markdown files. A corpus addition/removal still changes the corpus fingerprint and refreshes the index set.
4. Cold single-class audit time improves by at least 25% against a fresh-cache baseline on the same machine and corpus. If exact compatibility prevents this threshold, stop and report measured results rather than weakening checks or accepting output drift.
5. Warm-run behavior and existing audit verdicts are unchanged.

## Design

Introduce one per-file markdown parser that returns JSON-native local facts for a `(release, document)` pair:

- table captions, in source order, keyed by table ID;
- Package rows attributed to `(table ID, class declaration)` using the existing nearest matching caption and nearby orphan-Package rules;
- Base rows attributed to table IDs using the existing declaration/caption attribution, fragment merge and row-order semantics.

Register this parser with the existing `_file_index` mechanism under a corpus-domain file index. Its per-file partials use the current file stamp (mtime, size and audit-script stamp), so an unchanged file is reused and a changed file is re-parsed. The corpus fingerprint continues to account for markdown changes and release-corpus membership.

Keep `_spec_tables()`, `_spec_package_rows()` and `_spec_base_rows()` as the same helper interfaces and result shapes used by audit checks. Each becomes a projection/fold over the shared file index. Keep their existing keying semantics: captions use `{release: {document: {table ID: captions}}}`; Package and Base rows include `(release, document, table ID)` because IDs are not globally unique. Preserve the existing codecs for tuple-keyed indexes or derive those projections from the file index without changing serialized formats relied upon elsewhere.

`_spec_attr_rows_in()` remains a lazy per-document parser in this change. It is often used for only a few cited documents; eagerly parsing Attribute rows for every corpus file would increase unnecessary work and enlarge the persistent index. This boundary can be revisited only with measurements and parity tests.

No audit check, warning/failure policy, citation precedence, corpus order, or source-of-truth rule changes. Do not change the trust boundary: PDF/markdown remain the spec source; XSD remains the validation source.

## Test plan

Write tests before implementation:

1. Add an independent compatibility oracle using synthetic markdown fixtures that exercise every attribution edge case listed above. Pin exact output of the current caption, Package and Base helpers for both releases and documents.
2. Add a shared-index test that counts file reads while building all three projections and proves each markdown file is opened at most once in a cold build.
3. Add per-file invalidation tests: unchanged files are reused; editing one document reparses exactly that document; adding a markdown file is detected by the corpus fingerprint.
4. Keep existing focused tests (`test_audit_class_package_rows.py`, `test_audit_class_span.py`, `test_audit_class_citation_drift.py`, and `test_audit_class_cache.py`) passing unchanged.
5. Compare complete audit JSON for a fixed representative class set before and after the change, with the same corpus and cleared cache. Any differing check code or verdict blocks the change until explained and approved.
6. Benchmark the cold-cache single-class audit five times before and after, deleting only the audit cache between runs. Compare medians on the same machine; retain the change only if the acceptance threshold is met. Also capture warm timings to ensure no material regression.

## Risks and mitigations

- **Page-split attribution is subtle.** Reuse the current algorithms rather than simplifying their heuristics; expand synthetic fixtures before integration.
- **Mutable cache payloads can be accidentally changed by a projection.** Treat cached payloads as read-only and return fresh projection containers where callers could mutate them.
- **Cross-index cache keys can be ambiguous.** Keep release, document and table ID together wherever a row is document-scoped.
- **Stale cache compatibility.** The audit script stamp already invalidates cached file partials on implementation changes; preserve that behavior for this work.
- **Timing noise.** Use same-machine repeated medians and exact output parity; timings alone cannot justify a semantic change.

## Out of scope

- Replacing the whole JSON cache format or changing cache versioning.
- Making audit script edits stop invalidating cached partials.
- Per-file refactors for `WRITER-RELEASE-DOC`, `SPAN`, `KEYCOUNT`, `ELEMENT-OWNER`, or `DEP-STAMP` beyond the already-committed work.
- Changing test placement, project dependencies, `pypdf`, or the py-armodel2 adaptation.
