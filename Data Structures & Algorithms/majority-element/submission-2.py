class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq = 0
        maj = nums[0]
        for num in nums:
            if num == maj:
                freq = freq + 1
            elif freq == 0:
                maj = num
            else:
                freq -= 1
            
        return maj