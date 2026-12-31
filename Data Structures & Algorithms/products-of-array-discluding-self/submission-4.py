class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0]*n
        res[0] = 1
        prefix = 1
        for x in range(1,n):
            prefix = prefix * nums[x-1]
            res[x] = prefix
        suffix = 1
        for x in range(n-1,-1,-1):
            res[x] = res[x]*suffix
            suffix = suffix * nums[x]
        return res 
        
       




            

