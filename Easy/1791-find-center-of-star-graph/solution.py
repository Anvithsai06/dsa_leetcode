class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        degree={i:0 for i in range(len(edges)+1)}
        l=[0]*(len(edges)+1)
        for u,v in edges:
            l[u-1]+=1
            l[v-1]+=1
        return l.index(max(l))+1
