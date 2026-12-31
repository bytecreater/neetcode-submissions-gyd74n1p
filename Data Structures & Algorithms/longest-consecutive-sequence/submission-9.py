class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        ans = 0
        for x in s:
            if (x - 1) not in s :
                length = 1
                num = x
                while (num + 1) in s:
                    length = length + 1
                    num = num + 1
                ans = max(ans,length)
        return ans


            
        