from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sd = Counter(s)
        td = Counter(t)

        if sd.keys() != td.keys():
            return False
        
        for k in sd.keys():
            if k not in td or sd[k] != td[k]:
                return False
        return True