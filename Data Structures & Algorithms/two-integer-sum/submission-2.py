class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ans = []
        hashmap = {}
        i = 0
        for num in range(len(nums)):
            k = target - nums[num]
            if k in hashmap:
                ans.extend([hashmap.get(k),num])
            hashmap[nums[num]] = i
            i = i + 1
        return ans
        
        