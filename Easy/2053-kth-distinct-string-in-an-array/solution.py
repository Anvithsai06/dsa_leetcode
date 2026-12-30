class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        l={}
        for i in arr:
            l[i]=l.get(i,0)+1
        a=[]
        for i in l:
            if l[i]==1:
                a.append(i)
        return a[k-1] if k<=len(a) else ""
