class Solution:
    def climbStairs(self, n: int) -> int:
        def memo(n, check):
            if n in check:
                return check[n]
            if n == 1:
                check[n] = n
                return 1
            if n == 2:
                check[n] = n
                return 2
            if n < 1:
                return 0

            check[n] = memo(n - 1, check) + memo(n - 2, check)
            return check[n]
        
        return memo(n, {})