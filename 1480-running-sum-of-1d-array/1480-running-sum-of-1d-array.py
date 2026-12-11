class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        arr = [0]*(len(nums)+1)
        
        for i in range(len(nums)):
            arr[i+1] = arr[i] + nums[i]
        return arr[1:]
        