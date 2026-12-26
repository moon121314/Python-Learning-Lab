numbers = [7]
target = 7

def binary_search(num:list, target: int) -> int:
    left = 0
    right = len(num) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if num[mid] == target:
            return mid
        if num[mid] < target:
            left = mid + 1
        else:
            right = mid -1
            
    return -1

print(binary_search(numbers,target))