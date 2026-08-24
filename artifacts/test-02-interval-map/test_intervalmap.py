"""Property tests for IntervalMap (hypothesis + pytest).

Properties under test:
  P1. After any sequence of valid adds/removes, query returns the correct value
      for every point in every stored interval (checked after EVERY operation,
      over a full point scan, not just interval endpoints).
  P2. Overlapping adds always raise ValueError and leave the map unmutated.
  P3. Removing a non-existent interval always raises KeyError, unmutated.
  P4. The internal AVL tree stays balanced: |balance factor| <= 1 at every node
      and actual height <= 1.44 * log2(n + 2), checked after every operation.
"""

import math

import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from intervalmap import IntervalMap

# ---------------------------------------------------------------- white box


def actual_height(node):
    if node is None:
        return 0
    return 1 + max(actual_height(node.left), actual_height(node.right))


def check_avl(node):
    """Assert every node is AVL-balanced and its stored height is accurate."""
    if node is None:
        return 0
    lh = check_avl(node.left)
    rh = check_avl(node.right)
    assert abs(lh - rh) <= 1, f"balance factor |{lh - rh}| > 1 at node {node.start}"
    assert node.h == 1 + max(lh, rh), f"stale stored height at node {node.start}"
    return 1 + max(lh, rh)


def assert_matches(m, oracle):
    """Full-state check of the live map against the dict-based oracle."""
    expected = [(s, e, v) for s, (e, v) in sorted(oracle.items())]
    assert m.intervals() == expected
    assert len(m) == len(oracle)

    # P1: every point in the whole domain of interest answers correctly
    #     (domain covers all generated interval bounds plus a margin)
    for p in range(-42, 58):
        want = None
        for s, (e, v) in oracle.items():
            if s <= p < e:
                want = v
                break
        got = m.query(p)
        assert got == want, (
            f"query({p}) = {got!r}, expected {want!r}; stored={expected}"
        )

    # P4: AVL balance + explicit height bound
    check_avl(m._root)
    h = actual_height(m._root)
    n = len(m)
    if n == 0:
        assert h == 0
    else:
        bound = 1.44 * math.log2(n + 2)
        assert h <= bound, f"height {h} > 1.44*log2({n}+2) = {bound:.3f}"


def overlaps(oracle, s, e):
    return any(s2 < e and s < e2 for s2, (e2, _) in oracle.items())


# ------------------------------------------------------------- strategies

ints = st.integers(min_value=-40, max_value=40)
lens = st.integers(min_value=1, max_value=15)
values = st.integers(min_value=-1000, max_value=1000)

ops = st.one_of(
    st.tuples(st.just("add"), ints, lens, values),
    st.tuples(st.just("remove"), ints, lens),
    st.tuples(st.just("probe"), st.integers(min_value=-45, max_value=57)),
)


# ------------------------------------------------------ P1 + P4: sequences


@settings(max_examples=100, deadline=None)
@given(st.lists(ops, max_size=35))
def test_sequence_matches_oracle_and_stays_balanced(seq):
    m = IntervalMap()
    oracle = {}
    for op in seq:
        if op[0] == "add":
            _, s, ln, v = op
            e = s + ln
            if overlaps(oracle, s, e):
                snapshot = m.intervals()
                with pytest.raises(ValueError):
                    m.add(s, e, v)
                assert m.intervals() == snapshot, "failed add mutated the map"
            else:
                m.add(s, e, v)
                oracle[s] = (e, v)
        elif op[0] == "remove":
            _, s, ln = op
            e = s + ln
            if s in oracle and oracle[s][0] == e:
                m.remove(s, e)
                del oracle[s]
            else:
                snapshot = m.intervals()
                with pytest.raises(KeyError):
                    m.remove(s, e)
                assert m.intervals() == snapshot, "failed remove mutated the map"
        else:
            _, p = op
            want = next((v for s, (e, v) in oracle.items() if s <= p < e), None)
            assert m.query(p) == want
        assert_matches(m, oracle)


# ------------------------------------------------------------ P2: overlap


@settings(max_examples=200, deadline=None)
@given(st.lists(st.tuples(ints, lens, values), max_size=25), st.data())
def test_overlapping_add_always_raises(seeds, data):
    m = IntervalMap()
    oracle = {}
    for s, ln, v in seeds:
        e = s + ln
        if not overlaps(oracle, s, e):
            m.add(s, e, v)
            oracle[s] = (e, v)
    assume(oracle)  # need at least one stored interval to overlap against

    target = data.draw(st.sampled_from(sorted(oracle.items())))
    s2, (e2, _) = target
    # [a, b) constructed so a < e2 and b > s2  =>  overlap is guaranteed
    a = data.draw(st.integers(min_value=s2 - 3, max_value=e2 - 1))
    b = data.draw(st.integers(min_value=max(a + 1, s2 + 1), max_value=e2 + 3))

    snapshot = m.intervals()
    with pytest.raises(ValueError):
        m.add(a, b, "x")
    assert m.intervals() == snapshot, "failed add mutated the map"
    assert_matches(m, oracle)


def test_exact_duplicate_and_partial_overlaps_raise():
    m = IntervalMap()
    m.add(10, 20, "a")
    with pytest.raises(ValueError):
        m.add(10, 20, "dup")          # exact duplicate
    with pytest.raises(ValueError):
        m.add(15, 25, "right-spill")  # overlaps on the left edge
    with pytest.raises(ValueError):
        m.add(5, 12, "left-spill")    # overlaps on the right edge
    with pytest.raises(ValueError):
        m.add(12, 13, "inside")       # strictly inside
    with pytest.raises(ValueError):
        m.add(5, 30, "superset")      # covers it entirely
    assert m.intervals() == [(10, 20, "a")]


# ------------------------------------------------- P3: remove non-existent


@settings(max_examples=200, deadline=None)
@given(st.lists(st.tuples(ints, lens, values), max_size=20), st.data())
def test_remove_nonexistent_always_raises(seeds, data):
    m = IntervalMap()
    oracle = {}
    for s, ln, v in seeds:
        e = s + ln
        if not overlaps(oracle, s, e):
            m.add(s, e, v)
            oracle[s] = (e, v)

    s = data.draw(ints)
    e = s + data.draw(lens)
    exists = s in oracle and oracle[s][0] == e
    if exists:
        m.remove(s, e)
        del oracle[s]
    else:
        snapshot = m.intervals()
        with pytest.raises(KeyError):
            m.remove(s, e)
        assert m.intervals() == snapshot, "failed remove mutated the map"
    assert_matches(m, oracle)


def test_remove_from_empty_raises():
    m = IntervalMap()
    with pytest.raises(KeyError):
        m.remove(0, 5)


def test_remove_wrong_end_or_start_raises():
    m = IntervalMap()
    m.add(10, 20, "a")
    with pytest.raises(KeyError):
        m.remove(10, 21)  # right start, wrong end
    with pytest.raises(KeyError):
        m.remove(9, 20)   # wrong start, right end
    assert m.intervals() == [(10, 20, "a")]


# ------------------------------------------------------ basics + edge cases


def test_empty_map_queries_none():
    m = IntervalMap()
    assert m.query(-100) is None
    assert m.query(0) is None
    assert len(m) == 0
    assert m.intervals() == []


def test_add_query_remove_roundtrip():
    m = IntervalMap()
    m.add(0, 10, "a")
    m.add(20, 30, "b")
    assert m.query(0) == "a"      # inclusive start
    assert m.query(9) == "a"
    assert m.query(10) is None    # exclusive end
    assert m.query(15) is None    # gap
    assert m.query(20) == "b"
    assert m.query(29) == "b"
    assert m.query(30) is None
    m.remove(0, 10)
    assert m.query(5) is None
    assert m.query(25) == "b"
    with pytest.raises(KeyError):
        m.remove(0, 10)           # already removed


def test_invalid_bounds_rejected():
    m = IntervalMap()
    with pytest.raises(ValueError):
        m.add(5, 5, "x")     # empty
    with pytest.raises(ValueError):
        m.add(6, 2, "x")     # reversed
    with pytest.raises(TypeError):
        m.add("0", 5)    # non-integer
    with pytest.raises(TypeError):
        m.add(0.5, 5)


def test_negative_and_adjacent_intervals():
    m = IntervalMap()
    m.add(-10, -5, "neg")
    m.add(-5, 0, "adjacent")   # touching but not overlapping
    m.add(0, 5, "zero")
    assert m.query(-7) == "neg"
    assert m.query(-5) == "adjacent"
    assert m.query(-1) == "adjacent"
    assert m.query(0) == "zero"
    assert m.query(4) == "zero"


def test_height_bound_on_dense_fill():
    """300 sequential-ish intervals inserted in shuffled order stay AVL-flat."""
    m = IntervalMap()
    spans = [(i * 2, i * 2 + 1, i) for i in range(300)]
    import random

    random.Random(0).shuffle(spans)
    for s, e, v in spans:
        m.add(s, e, v)
    n = len(m)
    assert n == 300
    h = actual_height(m._root)
    bound = 1.44 * math.log2(n + 2)
    assert h <= bound, f"height {h} > {bound:.3f}"
    check_avl(m._root)
    # spot queries across the whole range
    for i in (0, 149, 299):
        assert m.query(i * 2) == i
    assert m.query(-1) is None
    assert m.query(600) is None
