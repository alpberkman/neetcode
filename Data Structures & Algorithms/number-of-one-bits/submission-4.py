class Solution:
    def hammingWeight(self, n: int) -> int:
        # Naive
        ans = 0
        for i in range(32):
            ans += (n >> i) & 1
        return ans