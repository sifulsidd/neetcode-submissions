class Solution:
    def numDecodings(self, s: str) -> int:
        memo = {}
        def check(i):
            if i >= len(s):
                return 1
            if i in memo:
                return memo[i]
            if s[i] == "0":
                return 0
            
            # go up one digit 
            check_one = check(i + 1)

            check_two = 0
            # GO UP TWO digits
            if i + 1 < len(s) and 10 <= int(s[i:i+2]) <= 26:
                check_two = check(i + 2)
            
            memo[i] = check_one + check_two
            return memo[i]

        return check(0)
