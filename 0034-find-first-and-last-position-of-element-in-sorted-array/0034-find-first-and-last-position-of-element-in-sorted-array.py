import bisect
class Solution:
    def searchRange(self, nums: list[int], t: int) -> list[int]:
        if len(nums)==0:
            return [-1,-1]
        p = bisect_left(nums,t)
        q= bisect_right(nums,t)
        if p==q:
            return [-1,-1]
        return [p,q-1]