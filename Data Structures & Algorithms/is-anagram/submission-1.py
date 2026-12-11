from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        h, k = {}, {}
        for char in s:
            if char in h:
                h[char] += 1
            else:
                h[char] = 1
        for chars in t:
            if chars in k:
                k[chars] += 1
            else:
                k[chars] = 1

        if h == k:
            return True
        else:
            return False