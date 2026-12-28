class Solution:
    def simplifyPath(self, path: str) -> str:
        res=[]
        r=""
        for i in path:
            if i == "/":
                if len(r)>0:    
                    res.append(r)
                r=""
            else:
                r+=i
        if len(r)>0:
            res.append(r)
        r=[]
        for i in res:
            if i == '.':
                continue
            if i == '..':
                if r:
                    r.pop()
            else:
                r.append(i)
        res=""
        for i in r:
            res+='/'
            res+=i
        if res == "":
            return '/'
        return res
