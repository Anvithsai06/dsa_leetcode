class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        r=0
        n=len(nums)
        c,m=0,0
        while r<n:
            if nums[r] == 1:
                r+=1
                c+=1
                m=max(c,m)
            else:
                c=0
                r+=1
        return m
