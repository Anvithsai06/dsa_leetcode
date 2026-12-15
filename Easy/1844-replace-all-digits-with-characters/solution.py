class Solution:
    def replaceDigits(self, s: str) -> str:
        res=""
        for i in s:
            if i.isdigit():
                res+=chr(ord(res[-1])+int(i))
            else:
                res+=i
        return res
