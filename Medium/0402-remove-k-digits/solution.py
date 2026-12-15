class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        r = []
        for i in num:
            while k > 0 and r and r[-1]>i:
                r.pop()
                k -= 1
            r.append(i)
        if k > 0:
            r = r[:-k]
        res = "".join(r).lstrip('0')
        return res if res else "0"
