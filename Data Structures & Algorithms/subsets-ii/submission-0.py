class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        def backtrack(start, check):
            # we can just append every check version, because we need all subsets
            res.append(check.copy())
            
            for i in range(start, len(nums)):
                if i > start and nums[i] == nums[i - 1]:
                    continue
                check.append(nums[i])
                backtrack(i + 1, check)
                check.pop()
        backtrack(0, [])
        return res