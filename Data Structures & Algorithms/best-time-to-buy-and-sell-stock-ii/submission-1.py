class Solution:
    def maxProfit(self, nums: List[int]) -> int:
        min = nums[0]
        profit = 0
        for j in range(1,len(nums)):
            if nums[j] > min:
                profit = max(profit,profit + nums[j] - min)
            min = nums[j]
        return profit