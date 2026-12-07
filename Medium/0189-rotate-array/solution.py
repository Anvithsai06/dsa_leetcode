class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        """for i in range(k):
            l=nums.pop()
            nums.insert(0,l)
        print(nums)"""
        """while k>0:
            nums.insert(0,nums.pop())
            k-=1"""
        k = k % len(nums)
        nums.reverse()
        s = 0
        l = k-1
        while s<l:
            nums[s] = nums[s] ^ nums[l]
            nums[l] = nums[s] ^ nums[l]
            nums[s] = nums[s] ^ nums[l]
            s+=1
            l-=1
        s = k
        l = len(nums) - 1
        while s<l:
            nums[s] = nums[s] ^ nums[l]
            nums[l] = nums[s] ^ nums[l]
            nums[s] = nums[s] ^ nums[l]
            s+=1
            l-=1
        return nums
