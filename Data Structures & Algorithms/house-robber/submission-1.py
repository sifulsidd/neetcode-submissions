class Solution:
    def rob(self, nums: List[int]) -> int:
        # check = {}
        # def memo(i):
        #     if i in check:
        #         return check[i]

        #     if i >= len(nums):
        #         return 0
            
        #     check[i] = max(nums[i] + memo(i + 2), memo(i + 1))
        #     return check[i]
        # return max(memo(0), memo(1))

        dp = [0] * (len(nums) + 2) 
        for i in range(len(nums) - 1, -1, -1):
            dp[i] = max(nums[i] + dp[i + 2], dp[i + 1])
        
        return max(dp[0], dp[1])
        