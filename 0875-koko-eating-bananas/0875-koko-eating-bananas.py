class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l=1
        r=max(piles)
        ans=r
        while l<=r:
            mid=(l+r)//2
            c=0
            for j in piles:
                c+=(j+mid-1)//mid
            if c<=h:
                ans=mid
                r=mid-1
            else:
                l=mid+1
        return ans
        
class Solution1:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        n=len(piles)
        m=max(piles)
        c=0
        l=1
        ans=m
        if n==1:
            if piles[0]%h:
                c=c+1
            c=c+piles[0]//h
            return c
        if (h==n):
            return m
        while l<=m:
            mid=(l+m)//2
            c=0
            for j in piles:
                c+=(j+mid-1)//mid
            if c<=h:
                ans=mid
                m=mid-1
            else:
                l=mid+1
        return ans