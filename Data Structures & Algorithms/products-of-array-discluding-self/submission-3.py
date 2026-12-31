class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0]*n
        arr1 = [0]*n
        arr1[0] = 1
        prefix = 1
        for x in range(1,n):
            prefix = prefix * nums[x-1]
            arr1[x] = prefix
        suffix = 1
        arr2 = [0]*n
        arr2[n-1] = 1
        for x in range(n-2,-1,-1):
            suffix = suffix * nums[x+1]
            arr2[x] = suffix
        for x in range(n):
            res[x] = arr1[x] * arr2[x]
        return res




            

