class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        l = dict()
        for n in nums:
            if n in l.keys():
                return True
            else:
                l[n] = True
        return False