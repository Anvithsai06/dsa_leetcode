class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        l=[0]*(len(edges)+1)
        for u,v in edges:
            l[u-1]+=1
            l[v-1]+=1
        return l.index(max(l))+1
