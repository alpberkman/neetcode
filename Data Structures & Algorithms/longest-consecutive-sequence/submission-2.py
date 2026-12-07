class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return len(nums)

        nums.sort()
        print(nums)
        ans = 0
        seq = 1
        for i in range(1, len(nums)):
            if nums[i] == nums[i-1] + 1:
                seq += 1
            elif nums[i] == nums[i-1]:
                pass
            else:
                ans = max(ans, seq)
                seq = 1
        ans = max(ans, seq)
        return ans