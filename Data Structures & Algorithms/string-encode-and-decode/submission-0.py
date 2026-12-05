class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = ""
        for s in strs:
            ans += str(len(s)) + ' ' + s
        return ans

    def decode(self, s: str) -> List[str]:
        ans = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != ' ':
                j += 1
            lens = int(s[i:j])
            i = j + 1
            ans.append(s[i: i+lens])
            i += lens
        return ans