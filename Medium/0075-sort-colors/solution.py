class Solution:
    def sortColors(self, nums: List[int]) -> None:
        b=[0]*(max(nums)+1)
        for i in nums:
            b[i]+=1
        #COUNT SORT
        j=0
        for i in range(len(b)):
            while b[i]!=0:
                nums[j]=i
                j+=1
                b[i]-=1
