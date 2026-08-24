# Test 2: Executable Code + Property Tests

**Task:** Implement a Python class `IntervalMap` that maps non-overlapping integer intervals to values.

## Required Methods

- `add(start, end, value)` — inclusive start, exclusive end. Must raise `ValueError` if the new interval overlaps any existing interval.
- `query(point)` → returns the value at that point, or `None`. Must be O(log n).
- `remove(start, end)` — removes that exact interval if it exists, else raises `KeyError`.

## Property Tests (Hypothesis)

Write `hypothesis` property tests that verify:
1. After any sequence of valid adds/removes, `query` returns the correct value for every point in every stored interval.
2. Overlapping adds always raise.
3. Removing a non-existent interval always raises.
4. The internal tree remains balanced (height ≤ 1.44 log₂(n+2)).

## Verification

Run the tests. Report the final test output verbatim. If any test fails, show the minimal failing example and your fix.
