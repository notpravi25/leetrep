class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        left =0
        right =1
        nums.sort()
        while right < len(nums):
            if(nums[left]==nums[right]):
                return True
            left = left+1
            right = right+1
        return False