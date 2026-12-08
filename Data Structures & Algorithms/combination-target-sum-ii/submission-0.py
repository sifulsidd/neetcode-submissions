class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        def backtrack(start, total, check):
            if total == target:
                res.append(check.copy())
                return 
            if total > target:
                return 
            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                check.append(candidates[i])
                backtrack(i + 1, total + candidates[i], check)
                check.pop()
        
        backtrack(0,0, [])
        return res
            

