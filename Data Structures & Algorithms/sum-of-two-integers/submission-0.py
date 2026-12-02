class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF
        max_int = 0x7FFFFFFF

        while b != 0:
            carry = (a & b) << 1
            sum_without_carry = (a ^ b)
            a = sum_without_carry & mask
            b = carry & mask

        return a if a <= max_int else ~(a ^ mask)