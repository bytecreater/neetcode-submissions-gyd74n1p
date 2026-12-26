class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        sets = set()
        for x in nums:
            if x in sets:
                return True
            sets.add(x)
        return False
        