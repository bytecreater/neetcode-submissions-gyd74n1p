class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set()
        n = len(nums)
        if n == 0:
            return 0
        ans = 1
        for x in nums:
            s.add(x)
        for x in s:
            if (x - 1) not in s :
                length = 1
                num = x
                while (num + 1) in s:
                    length = length + 1
                    num = num + 1
                ans = max(ans,length)
        return ans


            
        