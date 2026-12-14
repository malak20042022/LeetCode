class Solution(object):
    def countPyramids(self, grid):
        m = len(grid)
        n = len(grid[0])
        total = 0
        dp = []
        for r in range(m):
            row = []
            for c in range(n):
                row.append(0)
            dp.append(row)

        for r in range(m - 1, -1, -1):
            for c in range(n):
                if grid[r][c] == 1:
                    if r + 1 < m and grid[r + 1][c] == 1:
                        left_val = dp[r + 1][c - 1] if c - 1 >= 0 else 0
                        mid_val = dp[r + 1][c]
                        right_val = dp[r + 1][c + 1] if c + 1 < n else 0

                        min_val = left_val
                        if mid_val < min_val:
                            min_val = mid_val
                        if right_val < min_val:
                            min_val = right_val

                        dp[r][c] = 1 + min_val
                    else:
                        dp[r][c] = 1

                    if dp[r][c] > 1:
                        total += dp[r][c] - 1

        inv_dp = []
        for r in range(m):
            row = []
            for c in range(n):
                row.append(0)
            inv_dp.append(row)

        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    if r - 1 >= 0 and grid[r - 1][c] == 1:
                        left_val = inv_dp[r - 1][c - 1] if c - 1 >= 0 else 0
                        mid_val = inv_dp[r - 1][c]
                        right_val = inv_dp[r - 1][c + 1] if c + 1 < n else 0

                        min_val = left_val
                        if mid_val < min_val:
                            min_val = mid_val
                        if right_val < min_val:
                            min_val = right_val

                        inv_dp[r][c] = 1 + min_val
                    else:
                        inv_dp[r][c] = 1

                    if inv_dp[r][c] > 1:
                        total += inv_dp[r][c] - 1

        return total
        
