# Class-based release sniffing — design

Date: 2026-12-20
Status: approved by user

## Context

`src/armodel/arxml_io.py` exposes `sniff_release(filename)` as a module-level
function. It walks the ARXML with `ET.iterparse`, finds the `AUTOSAR` root and
resolves its `xsi:schemaLocation` through `release_from_schema_location()` from
`src/armodel/release.py`. Its only caller is
`ARXMLParserFactory.create_from_file`, which currently calls the free function.
The factory classes in the same module (`ARXMLParserFactory`,
`ARXMLWriterFactory`) already express their extension points as classmethods.

## Goal

Own release sniffing in `ARXMLParserFactory` as a classmethod, remove the free
function, and update the tests. No change to sniffing behaviour or to writer
creation.

## Design

### API

```python
class ARXMLParserFactory(object):
    @classmethod
    def sniff_release(cls, filename: str) -> Optional[str]: ...

    @classmethod
    def create_from_file(cls, filename: str, options: Optional[Dict] = None) -> ARXMLParser:
        return cls.create(cls.sniff_release(filename), options)
```

- `ARXMLParserFactory.sniff_release` contains the current function body
  verbatim: `ET.iterparse` over `("start",)`, local-name check for `AUTOSAR`,
  the debug log messages, and the `release_from_schema_location` lookup.
- Return type stays `Optional[str]`; `None` means "no AUTOSAR root" or "no
  known release declared".
- `create_from_file` calls `cls.sniff_release`, so a subclass can override the
  sniffing strategy without replacing the factory.

### Removed

- The module-level `sniff_release` function is deleted. There is no compatibility
  alias and no `DeprecationWarning` (user decision: remove entirely).

### Tests

- `tests/test_armodel/test_arxml_io.py`: replace
  `from armodel.arxml_io import ... sniff_release` with only the factory imports
  and change `sniff_release(path)` to `ARXMLParserFactory.sniff_release(path)`.
- Keep all existing assertions about sniff results, factory selection, warnings
  and `load`/`save` unchanged.

### Out of scope

- `release_from_schema_location` in `src/armodel/release.py` stays a function.
- No sniffing strategy hierarchy, namespace or filename fallback, and no change
  to the 2.x/3.x `3.2.3` resolution documented in `src/armodel/release.py`.
- `ARXMLWriterFactory` is untouched; it selects via the document release.

## Verification

- `python scripts/run_tests.py --no-coverage` green.
- `npm run lint` (flake8, ruff, ty) green.
- `npm run black-check` clean on touched files (pre-existing baseline failures
  elsewhere stay untouched).
- No remaining references to a module-level `sniff_release` in `src/` or `tests/`.
