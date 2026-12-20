nums = [8, 3, 12, 5, 9]
target = 5

def linear_search(nums: list[int], target: int) -> int:
    for  indx, num in enumerate(nums):
        if num == target:
            return indx
        
    return -1

print(linear_search(nums, 5))   
print(linear_search(nums, 12))  
print(linear_search(nums, 100)) 