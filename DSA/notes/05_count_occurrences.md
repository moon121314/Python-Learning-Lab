# Count Occurrences in a Sorted Array

## Prerequisites
- Binary Search
- First Occurrence
- Last Occurrence

## Brute Force
Traverse every element and count matches.

Time: O(n)
Space: O(1)

## Optimized Approach
1. Find first occurrence.
2. If first == -1, return 0.
3. Find last occurrence.
4. Return last - first + 1.

Time: O(log n)
Space: O(1)

## Pattern Recognition
Sorted array + duplicate elements +
count or range = Boundary Binary Search.

## Source
Amazon_DSA.pdf, page 3.
Historical interview question bank.