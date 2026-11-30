class Solution:
    def climbStairs(self, n: int) -> int:
        def memo(n, check):
            if n in check:
                return check[n]
            if n <= 2:
                check[n] = n
                return check[n]

            check[n] = memo(n - 1, check) + memo(n - 2, check)
            return check[n]
        
        return memo(n, {})