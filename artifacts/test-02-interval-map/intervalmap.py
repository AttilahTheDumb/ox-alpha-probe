"""IntervalMap: map non-overlapping half-open integer intervals [start, end) to values.

Backed by an AVL tree keyed on interval start. Every public operation that touches
the tree (add, remove, overlap check, query) is O(log n) in the number of stored
intervals; the tree height is guaranteed <= 1.44 * log2(n + 2) by the AVL property,
which the property tests verify after every single operation.

Design notes
------------
- add() rejects any overlap with an existing interval (ValueError), including an
  exact duplicate. Degenerate intervals (start >= end) are also ValueError, and
  non-integer bounds are TypeError.
- query(point) finds the stored interval with the largest start <= point (floor
  search) and returns its value iff point < that interval's end, else None.
  Note: if you store None as a value, a hit is indistinguishable from a miss.
- remove(start, end) deletes the exact interval or raises KeyError.
- intervals() returns the stored (start, end, value) triples in key order.
"""

from __future__ import annotations

from typing import Any, List, Optional, Tuple


class _Node:
    __slots__ = ("start", "end", "value", "left", "right", "h")

    def __init__(self, start: int, end: int, value: Any):
        self.start = start
        self.end = end
        self.value = value
        self.left: Optional["_Node"] = None
        self.right: Optional["_Node"] = None
        self.h = 1


def _height_of(node: Optional[_Node]) -> int:
    return node.h if node is not None else 0


def _update(node: _Node) -> None:
    node.h = 1 + max(_height_of(node.left), _height_of(node.right))


def _balance_of(node: Optional[_Node]) -> int:
    return 0 if node is None else _height_of(node.left) - _height_of(node.right)


def _rotate_right(y: _Node) -> _Node:
    x = y.left
    y.left = x.right
    x.right = y
    _update(y)
    _update(x)
    return x


def _rotate_left(x: _Node) -> _Node:
    y = x.right
    x.right = y.left
    y.left = x
    _update(x)
    _update(y)
    return y


def _rebalance(node: _Node) -> _Node:
    _update(node)
    bf = _balance_of(node)
    if bf > 1:                              # left-heavy
        if _balance_of(node.left) < 0:      # Left-Right case
            node.left = _rotate_left(node.left)
        return _rotate_right(node)          # Left-Left case
    if bf < -1:                             # right-heavy
        if _balance_of(node.right) > 0:     # Right-Left case
            node.right = _rotate_right(node.right)
        return _rotate_left(node)           # Right-Right case
    return node


class IntervalMap:
    """A mapping from non-overlapping half-open integer intervals to values."""

    def __init__(self) -> None:
        self._root: Optional[_Node] = None
        self._n = 0

    # ------------------------------------------------------------------ utils

    @staticmethod
    def _check_bounds(start: Any, end: Any) -> None:
        if (
            isinstance(start, bool) or isinstance(end, bool)
            or not isinstance(start, int) or not isinstance(end, int)
        ):
            raise TypeError("interval bounds must be integers")
        if start >= end:
            raise ValueError(f"invalid interval [{start}, {end}): start must be < end")

    def _floor(self, point: int) -> Optional[_Node]:
        """Node with the largest start <= point, or None. O(log n)."""
        node, best = self._root, None
        while node is not None:
            if node.start <= point:
                best = node
                node = node.right
            else:
                node = node.left
        return best

    def _ceil_strict(self, point: int) -> Optional[_Node]:
        """Node with the smallest start > point, or None. O(log n)."""
        node, best = self._root, None
        while node is not None:
            if node.start > point:
                best = node
                node = node.left
            else:
                node = node.right
        return best

    def _find(self, start: int) -> Optional[_Node]:
        node = self._root
        while node is not None:
            if start == node.start:
                return node
            node = node.left if start < node.start else node.right
        return None

    def _overlaps(self, start: int, end: int) -> bool:
        """True iff [start, end) intersects any stored interval. O(log n)."""
        fl = self._floor(start)
        if fl is not None and fl.end > start:       # predecessor spills into us
            return True
        succ = self._ceil_strict(start)
        return succ is not None and succ.start < end  # successor starts inside us

    def _insert(self, node: Optional[_Node], new: _Node) -> _Node:
        if node is None:
            return new
        if new.start < node.start:
            node.left = self._insert(node.left, new)
        else:
            # starts are unique: overlap check runs before insertion
            node.right = self._insert(node.right, new)
        return _rebalance(node)

    def _delete(self, node: Optional[_Node], start: int) -> Tuple[Optional[_Node], Optional[_Node]]:
        if node is None:
            return None, None
        if start < node.start:
            node.left, removed = self._delete(node.left, start)
        elif start > node.start:
            node.right, removed = self._delete(node.right, start)
        else:
            removed = node
            if node.left is None:
                return node.right, node
            if node.right is None:
                return node.left, node
            succ = node.right                       # in-order successor
            while succ.left is not None:
                succ = succ.left
            node.start, node.end, node.value = succ.start, succ.end, succ.value
            node.right, _ = self._delete(node.right, succ.start)
        return _rebalance(node), removed

    def _inorder(self, node: Optional[_Node], out: List[Tuple[int, int, Any]]) -> None:
        if node is None:
            return
        self._inorder(node.left, out)
        out.append((node.start, node.end, node.value))
        self._inorder(node.right, out)

    # ----------------------------------------------------------- public API

    def add(self, start: int, end: int, value: Any) -> None:
        """Map [start, end) -> value. ValueError if it overlaps any stored interval."""
        self._check_bounds(start, end)
        if self._overlaps(start, end):
            raise ValueError(f"[{start}, {end}) overlaps an existing interval")
        self._root = self._insert(self._root, _Node(start, end, value))
        self._n += 1

    def query(self, point: int) -> Optional[Any]:
        """Value stored for the interval containing point, else None. O(log n)."""
        if isinstance(point, bool) or not isinstance(point, int):
            raise TypeError("point must be an integer")
        node = self._floor(point)
        if node is not None and point < node.end:
            return node.value
        return None

    def remove(self, start: int, end: int) -> None:
        """Remove the exact interval [start, end). KeyError if it is not stored."""
        self._check_bounds(start, end)
        node = self._find(start)
        if node is None or node.end != end:
            raise KeyError(f"no stored interval [{start}, {end})")
        self._root, _removed = self._delete(self._root, start)
        self._n -= 1

    def intervals(self) -> List[Tuple[int, int, Any]]:
        """All stored (start, end, value) triples, ordered by start."""
        out: List[Tuple[int, int, Any]] = []
        self._inorder(self._root, out)
        return out

    def __len__(self) -> int:
        return self._n

    def __repr__(self) -> str:
        return f"IntervalMap({self.intervals()!r})"
