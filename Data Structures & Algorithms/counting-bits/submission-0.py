class Solution:
    def countBits(self, n: int) -> List[int]:

        ans = [0, 1]
        while len(ans) < n+1:
            ans = ans + [i+1 for i in ans]
        return ans[0:n+1]