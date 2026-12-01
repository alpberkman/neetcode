class Solution:
    def hammingWeight(self, n: int) -> int:
        # Naive
        ans = 0
        for i in range(32):
            ans += (n >> i) & 1
        return ans

        # Optimized
        # ans = 0
        # while n:
        #     ans += n & 1
        #     n >>= 1
        # return ans