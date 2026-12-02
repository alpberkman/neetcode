class Solution:
    def isPalindrome(self, s: str) -> bool:
        ns = ""
        for c in s:
            if c.isalnum():
                ns += c.lower()

        for i in range(int(len(ns)/2)):
            if ns[i] != ns[len(ns)-1-i]:
                return False
        return True