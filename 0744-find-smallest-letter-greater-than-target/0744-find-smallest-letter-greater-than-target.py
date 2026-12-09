class Solution:
    def nextGreatestLetter(self, let: list[str], t: str) -> str:
        l=0
        r=len(let)-1
        ans = 0
        while l<=r:
            mid = (l+r)//2
            if let[mid]>t:
                ans = mid
                r= mid-1
            else:
                l = mid+1
        return let[ans%len(let)]
