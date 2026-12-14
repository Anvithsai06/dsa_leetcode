class Solution:
    def validStrings(self, n: int) -> List[str]:
        def gen(n,s,res):
            if len(s)==n:
                res.append(s)
                return
            if s=="" or s[-1]!="0":
                gen(n,s+"0",res)
            gen(n,s+"1",res)
        res=[]
        gen(n,"",res)
        return res
