class Solution:
    def twoSum(self, nums: list[int], t: int) -> list[int]:
        hmap={}
        for i, n in enumerate(nums):
            hmap[n]=i
        for i, n in enumerate(nums):
            if t-n in hmap and hmap[t-n] != i:
                return [i,hmap[t-n]]