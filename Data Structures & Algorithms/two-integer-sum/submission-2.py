class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = dict()
        for i, k in enumerate(nums):
            if k in d.keys():
                d[k] += [i]
            else:
                d[k] = [i]

        for k in d.keys():
            if target - k in d:
                if k != target - k:
                    return [d[k][0], d[target - k][0]]
                elif len(d[k]) > 1:
                    return [d[k][0], d[k][1]]
        return [0, 0]