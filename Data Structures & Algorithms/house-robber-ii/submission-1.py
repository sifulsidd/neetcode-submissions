class Solution:
    def rob(self, nums: List[int]) -> int:
        # house robber 1 but 
        # 1: start at 1 ends at n   
        # 2: start at 0 end at n - 1
        if len(nums) == 1:
            return nums[0]
        def robber(lst):
            curr, after = 0, 0
            for num in lst:
                tmp = curr 
                curr = max(num + after, curr)
                after = tmp
            return curr
        
        return max(robber(nums[1:]), robber(nums[:len(nums) - 1]))
