class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # pro = 1
        # n_zero = 0
        # for n in nums:
        #     if n != 0:
        #         pro *= n
        #     else:
        #         n_zero += 1
        
        # if n_zero > 1:
        #     return [0] * len(nums)

        # ans = [0] * len(nums)
        # for i, n in enumerate(nums):
        #     if n_zero: 
        #         if n == 0:
        #             ans[i] = pro
        #     else: 
        #         ans[i] = pro // n
        
        # return ans

        ans = [0] * len(nums)
        pref = [1] * len(nums)
        suff = [1] * len(nums)

        for i in range(1, len(nums)):
            pref[i] = nums[i-1] * pref[i-1]
        for i in range(len(nums)-2, -1, -1):
            suff[i] = nums[i+1] * suff[i+1]
        for i in range(len(nums)):
            ans[i] = pref[i] * suff[i]
        
        return ans