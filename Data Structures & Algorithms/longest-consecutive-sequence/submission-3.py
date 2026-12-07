class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return len(nums)

        # nlogn solution 
        # nums.sort()
        # print(nums)
        # ans = 0
        # seq = 1
        # for i in range(1, len(nums)):
        #     if nums[i] == nums[i-1] + 1:
        #         seq += 1
        #     elif nums[i] == nums[i-1]:
        #         pass
        #     else:
        #         ans = max(ans, seq)
        #         seq = 1
        # ans = max(ans, seq)
        # return ans

        ans = 0
        nums_set = set(nums)
        for n in nums_set:
            ctr = 1
            if n - 1 not in nums_set:
                while n + ctr in nums_set:
                    ctr += 1
                ans = max(ans, ctr)
        return ans





        print(n)
        return 0