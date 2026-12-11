from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        h = defaultdict(list)
        for n in strs:
            key = "".join(sorted(n))
            h[key].append(n)
        
        return list(h.values())
