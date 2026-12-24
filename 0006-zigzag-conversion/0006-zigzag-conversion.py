class Solution:
    def convert(self, s: str, numRows: int) -> str:
        n=len(s)
        s1=""
        if numRows==1:
            return s
        if numRows>=n:
            return s
        skip = (numRows-1)*2
        for r in range(numRows):
            i = r
            while i < n:
                s1+=s[i]
                j = i + skip - 2 * r
                if 0 < r < numRows - 1 and j < n:
                    s1+=s[j]
                i += skip
        return s1