class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows=len(land)
        cols=len(land[0])
        L=[]
        for r in range(rows):
            for c in range(cols):
                if land[r][c]:
                    r2=r
                    while r2<rows and land[r2][c]:
                        c2=c
                        while c2<cols and land[r2][c2]:
                            land[r2][c2]=0
                            c2+=1
                        r2+=1
                    L.append([r,c,r2-1,c2-1])
        return L