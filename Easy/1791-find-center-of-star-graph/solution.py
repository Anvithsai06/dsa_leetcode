class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # degree={i:0 for i in range(len(edges)+2)}
        # for u,v in edges:
        #     degree[u]+=1
        #     degree[v]+=1
        # maxs=degree[0]
        # print(degree)
        # for i in range(len(degree)):
        #     if degree[i]>=maxs:
        #         maxs=degree[i]
        #         t=i
        # return t
        l=[0]*(len(edges)+1)
        for u,v in edges:
            l[u-1]+=1
            l[v-1]+=1
        return l.index(max(l))+1
