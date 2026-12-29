def binary_search(nums, target):
    left = 0
    right = len(nums) - 1
    
    while left <= right:
        mid = (left + right) //2
        
        if nums[mid] == target:
            return mid
        
        if nums[mid] < target:
            left = mid + 1
            
        else:
            right = mid - 1
    return -1






nums = [2, 5, 8, 12, 16, 23, 38]

print(binary_search(nums, 23))
print(binary_search(nums, 10))
print(binary_search([], 23))