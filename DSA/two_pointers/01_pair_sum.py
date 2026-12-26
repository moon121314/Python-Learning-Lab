def pair_sum(nums: list[int], target: int) -> list[int]:
    left = 0
    right = len(nums) - 1
    
    while left < right:
        total = nums[left] + nums[right]
        
        if total == target:
            return [left,right]
        
        if total < target:
            left +=1
        else:
            right -= 1
    return [-1,-1]

print(pair_sum([-3, -1, 0, 2, 5],2))
        