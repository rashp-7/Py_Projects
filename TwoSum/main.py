# Question:- Two Sum: given a list of integers and a target, return the indices of the two numbers that add up to the target. Aim for O(n) using a dictionary.
def TwoSum(nums, target):
    seen = {}
    for index,num in enumerate(nums):
        required = target - num
        if required in seen:
            return[seen[required],index]
        seen[num]=index
    return 'No two sum solution found'

if __name__ == '__main__':
    nums = [2, 0, 1, 7, 11]
    target = 9
    result = TwoSum(nums, target)
    print(result)