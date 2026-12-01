class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        total_sum = sum(nums)

        current_max = 0
        max_sum = float("-inf")

        current_min = 0
        min_sum = float("inf")

        for num in nums:

            current_max = max(num, current_max + num)
            max_sum = max(max_sum, current_max)

            current_min = min(num, current_min + num)
            min_sum = min(min_sum, current_min)

        if max_sum < 0:
            return max_sum

        return max(max_sum, total_sum - min_sum)        