class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l =1
        r = max(piles)
        while l<=r:
            mid = (l+r)//2
            s=0
            for i in piles:
                s= s+math.ceil(i/mid)
            if s >h:
                l = mid+1
            else:
                r= mid-1
        return l
