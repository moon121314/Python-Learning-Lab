import unittest
from importlib import import_module

binary = import_module("01_binary_search").binary_search
first = import_module("02_first_occurrence").first_occurrence
last = import_module("03_last_occurrence").last_occurrence
insert = import_module("04_search_insert_position").search_insert  # LeetCode 35
count = import_module("05_count_occurrences").count_occurrences
search_range = import_module("07_search_range").search_range


class SearchTests(unittest.TestCase):
    def test_boundaries(self):
        for nums in ([], [2], [2, 2, 2], [1, 3, 5], [1, 2, 2, 4]):
            for target in range(7):
                with self.subTest(nums=nums, target=target):
                    hits = [i for i, value in enumerate(nums) if value == target]
                    self.assertIn(binary(nums, target), hits or [-1])
                    left, right = (hits[0], hits[-1]) if hits else (-1, -1)
                    self.assertEqual(first(nums, target), left)
                    self.assertEqual(last(nums, target), right)
                    self.assertEqual(count(nums, target), len(hits))
                    self.assertEqual(search_range(nums, target), [left, right])
                    self.assertEqual(insert(nums, target), sum(x < target for x in nums))


if __name__ == "__main__":
    unittest.main()
