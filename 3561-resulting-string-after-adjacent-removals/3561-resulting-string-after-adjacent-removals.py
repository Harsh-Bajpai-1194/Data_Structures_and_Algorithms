class Solution:
    def resultingString(self, s: str) -> str:
        dict = {ch: {ascii_lowercase[i - 1], ascii_lowercase[i - 25]} for i, ch in enumerate(ascii_lowercase)}
        L = ['']
        for ch in s:
            if L[-1] in dict[ch]: L.pop()
            else: L.append(ch)
        return ''.join(L)