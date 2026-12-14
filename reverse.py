class Solution(object):
    def reverse(self, x):
        if x == 0:
            return 0

        is_neg = x < 0
        s = str(abs(x))

        rev_s = ""
        for ch in s:
            rev_s = ch + rev_s

        cleaned = ""
        found_non_zero = False
        for ch in rev_s:
            if ch != "0":
                found_non_zero = True
            if found_non_zero:
                cleaned = cleaned + ch

        if cleaned == "":
            return 0

        limit = "2147483648" if is_neg else "2147483647"
        if len(cleaned) > len(limit) or (len(cleaned) == len(limit) and cleaned > limit):
            return 0

        num = int(cleaned)
        if is_neg:
            return -num
        return num
