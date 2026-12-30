def first_occurrence(nums,target):
    left = 0
    right = len(nums) - 1
    result = -1
    
    while left <= right:
        mid = (left + right) // 2
        
        if nums[mid] == target:
            result = mid
            right = mid -1
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid -1
            
    return result


nums = [1, 2, 2, 2, 2, 3, 4]

print(first_occurrence(nums, 2))
print(first_occurrence(nums, 4))
print(first_occurrence(nums, 5))
print(first_occurrence([], 2))
            
     
     