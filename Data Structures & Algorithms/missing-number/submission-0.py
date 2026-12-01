class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        ts = int((1 + len(nums)) * len(nums) / 2)
        ns = sum(nums)
        ans = ts - ns
        return ans