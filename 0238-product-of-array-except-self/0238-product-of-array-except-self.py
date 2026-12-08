class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        m =[]
        p=1
        z = nums.count(0)
        if z>=2:
            return [0]*len(nums)
        for i in range(len(nums)):
            if nums[i] != 0:
                p=p*nums[i]
        for i in range(len(nums)):
            if z==1:
                if nums[i] == 0:
                    m.append(p)
                else:
                    m.append(0)
            else:
                m.append(p//nums[i])
        return m