from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cnt = Counter(nums)
        ks = [(cnt[k], k) for k in cnt.keys()]
        ks.sort(reverse=True)
        return [k for v, k in ks[0:k]]