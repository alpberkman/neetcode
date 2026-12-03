class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []

        nums.sort()

        for i in range(len(nums)-2):

            if nums[i] > 0:
                break

            if i > 0 and nums[i] == nums[i - 1]:
                continue

            l = i + 1
            r = len(nums) - 1
            while l < r:
                s = nums[l] + nums[i] + nums[r]
                if s == 0:
                    ans.append([nums[l], nums[i], nums[r]])
                if s < 0:
                    x = nums[l]
                    while l < r and x == nums[l]:
                        l += 1
                else:
                    x = nums[r]
                    while l < r and x == nums[r]:
                        r -= 1

        return ans

        