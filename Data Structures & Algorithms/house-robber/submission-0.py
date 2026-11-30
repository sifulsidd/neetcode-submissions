class Solution:
    def rob(self, nums: List[int]) -> int:
        check = {}
        def memo(i):
            if i in check:
                return check[i]

            if i >= len(nums):
                return 0
            
            check[i] = max(nums[i] + memo(i + 2), memo(i + 1))
            return check[i]
        return max(memo(0), memo(1))