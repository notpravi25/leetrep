class Solution:
    def numOfSubarrays(self, a: list[int], k: int, th: int) -> int:
        s=0
        l=0
        r=0
        c=0
        while r<len(a):
            s=s+a[r]
            if r-l+1==k:
                if s/k >=th:
                    c+=1
                s=s-a[l]
                l=l+1
            r=r+1
        return c