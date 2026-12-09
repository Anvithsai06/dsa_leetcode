class Solution:
    def frequencySort(self, s: str) -> str:
        asc=[]
        for i in s:
            asc.append(ord(i))
        l=[0]*(max(asc)+1)
        for i in asc:
            l[i]+=1
        res=""
        for i in range((len(s))):
            m=max(l)
            ind=l.index(m)
            while l[ind]!=0:
                res+=(chr(ind))
                l[ind]-=1
        return res
