class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        n = len(nums)
        pref = [0]*(n+1)
        suff = [0]*(n+1)
        for i in range(n):
            pref[i+1] = pref[i] + nums[i]
        for i in range(n-1,-1,-1):
            suff[i] = suff[i+1] + nums[i]
        for i in range(n):
            if pref[i] == suff[i+1]:
                return i
        return -1