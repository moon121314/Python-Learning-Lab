
def first_occurrence(nums: list[int], target: int) -> int:
    left = 0
    right = len(nums) - 1
    result = -1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            result = mid

            # Target found, but search further left
            right = mid - 1

        elif nums[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return result


numbers = [1, 2, 2, 2, 3, 4, 5]
target = 2

print(first_occurrence(numbers, target))
# Output: 1
