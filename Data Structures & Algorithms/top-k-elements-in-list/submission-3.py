from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # cnt = Counter(nums)
        # ks = [(v, k) for k, v in cnt.items()]
        # ks.sort(reverse=True)
        # return [k for v, k in ks[0:k]]
        cnt = Counter(nums)
        bucket = [[] for _ in range(len(nums) + 1)]
        for key, val in cnt.items():
            bucket[val].append(key)
        
        ans = []
        for val in range(len(bucket)-1, 0, -1):
            for i in bucket[val]:
                ans.append(i)
                if len(ans) == k:
                    return ans
        return ans