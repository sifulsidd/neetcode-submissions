class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = max(nums) 
        curMin, curMax = 1, 1
        
        for n in nums:
            if n == 0:
                curMin, curMax = 1, 1
                continue
            # keep track of curMax * n before changing it 
            tmp = curMax * n
            curMax = max(n * curMax, n * curMin, n) # maximum value will be current number of n multiplied by current number or n multiplied by current minimum for negative
            curMin = min(tmp, n * curMin, n) # same thing for min values 
            res = max(res, curMax)
        return res