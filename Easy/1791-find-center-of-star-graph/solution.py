class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        degree={i:0 for i in range(len(edges)+1)}
        for u,v in edges:
            degree[u-1]+=1
            degree[v-1]+=1
        maxs=degree[0]
        print(degree)
        for i in range(len(degree)):
            if degree[i]>=maxs:
                maxs=degree[i]
                t=i
        return t+1
