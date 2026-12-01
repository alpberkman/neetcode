class Solution:
    def hammingWeight(self, n: int) -> int:
        acc = 0
        for i in range(32):
            acc += (n >> i) & 1
        return acc