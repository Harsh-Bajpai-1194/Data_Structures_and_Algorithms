class Solution:
    def countBinarySubstrings(self, s: str) -> int:
        previous = 0
        current_element = 1
        num = 0
        # loop 
        for i in range(1, len(s)):
            if s[i] == s[i-1]:
                current_element = current_element + 1
            else:
                num = num + min(previous, current_element)
                previous = current_element
                current_element = 1
        return num + min(previous, current_element)