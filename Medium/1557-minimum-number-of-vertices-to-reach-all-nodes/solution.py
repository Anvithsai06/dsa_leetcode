class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: list[list[int]]) -> list[int]:
        degree={i:0 for i in range(n)}
        for u,v in edges:
           degree[v]+=1
        l=[]
        for i in degree:
           if degree[i]==0:
                l.append(i)
        return l
