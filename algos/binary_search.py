nums = [1, 3, 5, 7, 9, 11, 13, 15]
target = 11

def binary_search(nums: list[int], target: int) -> int:
    low = 0 
    high = len(nums) - 1
    
    while low <= high:
        mid = (low + high) // 2
        guess = nums[mid]
        
        if guess == target:
            return mid
        if guess > target:
            high = mid - 1
        else:
            low = mid + 1

    return -1