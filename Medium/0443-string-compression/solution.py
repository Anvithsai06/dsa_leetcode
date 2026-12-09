class Solution:
    def compress(self, chars: list[str]) -> int:
        i=0
        j=0
        res=[]
        end=len(chars)
        while j<end:
            c=1
            j=i+1
            while j<end and chars[i]==chars[j]:
                j+=1
                c+=1
            res.append(str(chars[i]))
            if c >1:
                res.extend(list(str(c)))
            i=j
        chars[:]=res
