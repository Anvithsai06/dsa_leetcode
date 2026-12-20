class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        def subarrays(start, i, mn, mx):
            nonlocal ans
            if i == n:
                return
            mn = min(mn, nums[i])
            mx = max(mx, nums[i])
            ans += mx - mn
            subarrays(start, i + 1, mn, mx)
        for i in range(n):
            subarrays(i, i, nums[i], nums[i])
        return ans
