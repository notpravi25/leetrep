
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        s = 0
        c= 0
        m = {0: 1}
        for i in nums:
            s += i
            if s-k in m:
                c+= m[s-k]
            m[s] = m.get(s,0)+1
        return c