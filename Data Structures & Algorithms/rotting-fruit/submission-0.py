class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque([])
        time = 0 
        visit = set()

        ROWS, COLS = len(grid), len(grid[0])
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    queue.append((r,c))
                    visit.add((r,c))
        directions = [[0,1], [0, -1], [-1, 0], [1, 0]]
        while queue:
            rotted = False
            for i in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in directions:
                    newR = r + dr
                    newC = c + dc
                    if min(newR, newC) < 0 or newR == ROWS or newC == COLS or grid[newR][newC] == 0 or (newR,newC) in visit:
                        continue
                    grid[newR][newC] = 2
                    visit.add((newR, newC))
                    queue.append((newR, newC))
                    rotted = True
            if rotted:
                time += 1

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return -1
        return time
