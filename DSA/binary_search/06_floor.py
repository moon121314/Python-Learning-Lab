
def find_floor(nums: list[int], target: int) -> int:
    left = 0
    right = len(nums) - 1
    result = -1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] <= target:
            result = mid
            left = mid + 1
        else:
            right = mid - 1

    return result


numbers = [2, 4, 6, 8, 10]
target = 7

index = find_floor(numbers, target)

print("Floor index:", index)

if index != -1:
    print("Floor value:", numbers[index])
else:
    print("No floor found")
