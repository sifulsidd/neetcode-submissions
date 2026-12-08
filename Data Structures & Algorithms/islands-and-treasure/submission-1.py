class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        queue = deque([])
        visit = set()
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    queue.append([0, r, c])
                    
        
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        while queue:
            counter, r, c = queue.popleft()
            visit.add((r,c))
            for dr, dc in directions:
                newR = r + dr 
                newC = c + dc
                if (min(newR, newC) < 0 or newR == ROWS or newC == COLS
                    or grid[newR][newC] == -1 or grid[newR][newC] == 0 or grid[newR][newC] != 2147483647) or (newR, newC) in visit:
                    continue
                    
                grid[newR][newC] = counter + 1
                queue.append([counter + 1, newR, newC])