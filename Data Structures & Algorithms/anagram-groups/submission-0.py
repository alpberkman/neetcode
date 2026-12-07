from collections import Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        xs = [Counter(s) for s in strs]

        lut = {}
        for i, x in enumerate(xs):
            xarr = [0] * 256
            for k, v in x.items():
                xarr[ord(k)] = v
            key = tuple(xarr)
            if key not in lut:
                lut[key] = [strs[i]]
            else:
                lut[key] += [strs[i]]

        return list(lut.values())