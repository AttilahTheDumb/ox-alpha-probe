# Test 2 Artifact: AVL IntervalMap + Hypothesis Property Tests

## Files

- `intervalmap.py` — The implementation
- `test_intervalmap.py` — Hypothesis property tests
- `pytest-output.txt` — Final green run (11 passed)

## How to Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install hypothesis pytest
pytest test_intervalmap.py -v
```

## Design

- AVL tree keyed on interval start
- O(log n) add, remove, query, overlap-check
- Height bound: ≤ 1.44·log₂(n+2) — verified after every operation

## Bugs Found and Fixed

1. **Tuple unpacking bug:** `_delete` returned `(new_root, removed_node)` but `remove()` assigned the whole tuple to `self._root`, corrupting the tree. Caught by deterministic round-trip test.
2. **Test bug:** `test_invalid_bounds_rejected` called `m.add(5, 5)` missing the required `value` argument.

Both fixed. All 11 tests pass across multiple Hypothesis seeds.
