class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        ans = 0
        i = 0
        while i < n:
            if hamsters[i] == 'H':
                if i + 1 < n and hamsters[i + 1] == '.':
                    ans += 1
                    i += 3
                    continue
                elif i > 0 and hamsters[i - 1] == '.': ans += 1
                else: return -1
            i += 1
        return ans