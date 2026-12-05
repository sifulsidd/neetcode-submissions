class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        check = {}
        def dfs(amount, index):
            if index >= len(coins) or amount < 0:
                return float("inf")
            if amount == 0:
                return 0
            if (amount, index) in check:
                return check[(amount,index)]
            take = 1 + dfs(amount - coins[index], index)
            skip = dfs(amount, index + 1)
            check[(amount, index)] = min(take, skip)
            return check[(amount,index)]
        return -1 if dfs(amount, 0) == float("inf") else dfs(amount, 0)    