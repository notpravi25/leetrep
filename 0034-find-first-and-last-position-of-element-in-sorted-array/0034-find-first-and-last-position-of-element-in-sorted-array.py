class Solution:
    def searchRange(self, nums: list[int], t: int) -> list[int]:
        l=0
        r=len(nums)-1
        ans=-1
        pns=-1
        while l<=r:
            mid = (l+r)//2
            if nums[mid] == t:
                ans = mid
                r=mid-1

            elif nums[mid]>t:
                r=mid-1
            else:
                l=mid+1
        l=0
        r=len(nums)-1
        while l<=r:
            mid = (l+r)//2
            if nums[mid] == t:
                pns = mid
                l=mid+1

            elif nums[mid]>t:
                r=mid-1
            else:
                l=mid+1
        return [ans,pns]