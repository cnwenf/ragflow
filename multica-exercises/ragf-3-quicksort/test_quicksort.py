"""Tests for quicksort.

Run with either runner, no third-party dependencies required:

    python3 -m unittest test_quicksort.py -v
    python3 -m pytest test_quicksort.py -v
"""

import random
import unittest

from quicksort import quicksort


class QuicksortEdgeCaseTests(unittest.TestCase):
    def test_empty_list(self):
        self.assertEqual(quicksort([]), [])

    def test_single_element(self):
        self.assertEqual(quicksort([42]), [42])

    def test_two_elements_in_order(self):
        self.assertEqual(quicksort([1, 2]), [1, 2])

    def test_two_elements_reversed(self):
        self.assertEqual(quicksort([2, 1]), [1, 2])

    def test_all_elements_identical(self):
        self.assertEqual(quicksort([7] * 1000), [7] * 1000)

    def test_all_elements_identical_small_range(self):
        self.assertEqual(quicksort([3, 3, 3, 3]), [3, 3, 3, 3])

    def test_duplicates_are_kept(self):
        self.assertEqual(quicksort([4, 1, 4, 2, 4, 1, 2]), [1, 1, 2, 2, 4, 4, 4])

    def test_already_sorted_ascending(self):
        data = list(range(2000))
        self.assertEqual(quicksort(data), data)

    def test_already_sorted_descending(self):
        data = list(range(2000, 0, -1))
        self.assertEqual(quicksort(data), list(range(1, 2001)))

    def test_negative_numbers(self):
        self.assertEqual(quicksort([-3, 5, -10, 0, -3, 8, -1]), [-10, -3, -3, -1, 0, 5, 8])

    def test_mixed_signs_with_extremes(self):
        data = [0, -1, 1, -(2**31), 2**31 - 1, -100, 100]
        self.assertEqual(quicksort(data), sorted(data))

    def test_floats(self):
        data = [3.5, -1.25, 0.0, 2.5, -1.25]
        self.assertEqual(quicksort(data), [-1.25, -1.25, 0.0, 2.5, 3.5])

    def test_strings_are_comparable(self):
        self.assertEqual(quicksort(["pear", "apple", "fig"]), ["apple", "fig", "pear"])

    def test_input_list_is_not_modified(self):
        original = [5, -1, 3, 3, 0]
        snapshot = list(original)
        result = quicksort(original)
        self.assertEqual(original, snapshot)
        self.assertIsNot(result, original)

    def test_returns_new_list_for_single_element(self):
        original = [1]
        result = quicksort(original)
        self.assertEqual(result, [1])
        self.assertIsNot(result, original)

    def test_random_arrays_match_builtin_sort(self):
        rng = random.Random(20261209)
        for size in (0, 1, 2, 3, 15, 16, 17, 50, 500):
            for _ in range(20):
                data = [rng.randint(-1000, 1000) for _ in range(size)]
                self.assertEqual(quicksort(data), sorted(data), msg=f"size={size}")

    def test_sorted_large_input_keeps_recursion_shallow(self):
        data = list(range(50000))
        self.assertEqual(quicksort(data), data)


if __name__ == "__main__":
    unittest.main()
