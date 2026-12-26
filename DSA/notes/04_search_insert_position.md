# Search Insert Position — Lower Bound

## Definition
Find the first index where the value
is greater than or equal to the target.

## Core Logic

if nums[mid] < target:
    left = mid + 1
else:
    right = mid - 1

return left

## Requirements
Sorted array.

## Complexity
Time: O(log n)
Auxiliary space: O(1)

## Edge Cases
- Empty array: return 0.
- Target smaller than all: return 0.
- Target greater than all: return len(nums).
- Duplicate target: return first occurrence.

## Important
Finding insertion position: O(log n).
Actual Python list insertion: O(n) worst case.