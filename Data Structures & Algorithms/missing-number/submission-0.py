class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        ts = int((1 + len(nums)) * len(nums) / 2)
        ns = sum(nums)
        return ts - ns

        # XOR
        # ans = 0
        # for i in range(len(nums)+1):
        #     ans ^= i
        # for n in nums:
        #     ans ^= n
        # return ans