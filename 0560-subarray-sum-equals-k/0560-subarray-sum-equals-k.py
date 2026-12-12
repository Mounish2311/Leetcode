
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = {0: 1}
        current_sum = 0
        count = 0

        for num in nums:
            current_sum += num

            count += prefix.get(current_sum - k, 0)

            prefix[current_sum] = prefix.get(current_sum, 0) + 1

        return count
