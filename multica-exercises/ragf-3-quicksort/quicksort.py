"""Quicksort: a divide-and-conquer sorting algorithm.

Quicksort picks a pivot, partitions the remaining elements into a "smaller"
side and a "not smaller" side, and then sorts both sides recursively. Because
the two sides can be sorted independently and never need to be merged, the
whole array is ordered once every partition has at most one element.

This implementation:

* copies the input before sorting, so callers keep their list untouched;
* compares items with ``<`` and ``>`` only, so any mutually comparable
  elements (ints, floats, strings) work;
* uses median-of-three pivots plus an insertion-sort cutoff for the small
  ranges where recursion costs more than it saves;
* recurses into the smaller partition and loops over the larger one, which
  keeps the recursion depth at O(log n) even for adversarial inputs.

Complexities (n = number of items):

* Average: O(n log n) comparisons and O(log n) extra space.
* Worst case: O(n^2) comparisons, e.g. when every pivot is the minimum or
  maximum of its range; extra space stays O(log n) thanks to the
  smaller-side recursion described above.
"""

_INSERTION_SORT_CUTOFF = 16


def quicksort(items: list) -> list:
    """Return a new list containing ``items`` sorted in ascending order.

    The input list is never modified; the returned list is always a fresh
    object, even when ``items`` has zero or one element.

    Args:
        items: Any sequence of mutually comparable elements.

    Returns:
        A new list with the same elements in ascending order.
    """
    result = list(items)
    if len(result) > 1:
        _sort(result, 0, len(result) - 1)
    return result


def _sort(seq: list, lo: int, hi: int) -> None:
    """Sort the inclusive range ``seq[lo:hi + 1]`` in place."""
    while lo < hi:
        if hi - lo < _INSERTION_SORT_CUTOFF:
            _insertion_sort(seq, lo, hi)
            return

        pivot_index = _median_of_three(seq, lo, hi)
        pivot = seq[pivot_index]
        split = _partition(seq, lo, hi, pivot)

        # Recurse into the smaller side and loop over the larger one so the
        # stack depth stays O(log n) even when partitions are very unbalanced.
        if split - lo < hi - split:
            _sort(seq, lo, split)
            lo = split + 1
        else:
            _sort(seq, split + 1, hi)
            hi = split


def _median_of_three(seq: list, lo: int, hi: int) -> int:
    """Order ``seq[lo]``, ``seq[mid]``, ``seq[hi]`` and return the middle one.

    Placing the median at ``seq[mid]`` makes already sorted and reversed
    inputs split evenly instead of degrading to quadratic behaviour.
    """
    mid = (lo + hi) // 2
    if seq[mid] < seq[lo]:
        seq[mid], seq[lo] = seq[lo], seq[mid]
    if seq[hi] < seq[lo]:
        seq[hi], seq[lo] = seq[lo], seq[hi]
    if seq[hi] < seq[mid]:
        seq[hi], seq[mid] = seq[mid], seq[hi]
    return mid


def _partition(seq: list, lo: int, hi: int, pivot) -> int:
    """Hoare partition around ``pivot``; return the split boundary.

    Elements at or below the boundary are not greater than any element above
    it. Equal keys are split across both sides, so inputs with many duplicates
    still run in O(n log n).
    """
    i, j = lo, hi
    while True:
        while seq[i] < pivot:
            i += 1
        while seq[j] > pivot:
            j -= 1
        if i >= j:
            return j
        seq[i], seq[j] = seq[j], seq[i]
        i += 1
        j -= 1


def _insertion_sort(seq: list, lo: int, hi: int) -> None:
    """Sort the small inclusive range ``seq[lo:hi + 1]`` in place."""
    for i in range(lo + 1, hi + 1):
        current = seq[i]
        j = i - 1
        while j >= lo and seq[j] > current:
            seq[j + 1] = seq[j]
            j -= 1
        seq[j + 1] = current
