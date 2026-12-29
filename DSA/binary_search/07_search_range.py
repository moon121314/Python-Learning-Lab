"""LeetCode 34. Reuse both boundary searches from the count exercise."""

from importlib import import_module

bounds = import_module("05_count_occurrences")


def search_range(nums: list[int], target: int) -> list[int]:
    return [bounds.first_occurrence(nums, target), bounds.last_occurrence(nums, target)]


if __name__ == "__main__":
    print(search_range([5, 7, 7, 8, 8, 10], 8))
