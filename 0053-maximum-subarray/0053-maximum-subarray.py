class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current=maximum=nums[0]

        for i in range(1,len(nums)):
            current=max(nums[i],current+nums[i])
            maximum=max(current,maximum)
        
        return maximum