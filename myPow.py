class Solution(object):
    def myPow(self, x, n):
        if n < 0:
            x = 1.0 / x
            n = -n

        result = 1.0
        for i in range(n):
            result *= x

        return result
        
