class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        def backtrack(index, check):
            if index == len(nums):
                res.append(check.copy())
                return 
            
            check.append(nums[index])
            backtrack(index +1, check)
            check.pop()
            backtrack(index + 1, check)
        
        backtrack(0, [])
        return res
        