class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        seen=set(nums)
        missing=1

        while missing in seen:
            missing+=1
        return missing