class Solution(object):
    def isMatch(self, s, p):
        memo = {}

        def match(i, j):
            if (i, j) in memo:
                return memo[(i, j)]

            if j == len(p):
                ans = i == len(s)
                memo[(i, j)] = ans
                return ans

            first_match = i < len(s) and (p[j] == s[i] or p[j] == ".")

            if j + 1 < len(p) and p[j + 1] == "*":
                skip_star = match(i, j + 2)
                use_star = first_match and match(i + 1, j)
                ans = skip_star or use_star
            else:
                ans = first_match and match(i + 1, j + 1)

            memo[(i, j)] = ans
            return ans

        return match(0, 0)
        
