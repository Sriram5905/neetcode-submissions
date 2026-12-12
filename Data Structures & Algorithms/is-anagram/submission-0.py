class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash = set()
        sorted_s = "".join(sorted(s))
        sorted_t = "".join(sorted(t))
        if sorted_s.casefold() == sorted_t.casefold():
            return True
        else:
            return False
        