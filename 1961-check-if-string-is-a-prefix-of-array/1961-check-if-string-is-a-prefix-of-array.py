class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        a = ""
        for d in words:
            a += d
            if a == s:
                return True
            if len(a) >= len(s):
                return False
        return False