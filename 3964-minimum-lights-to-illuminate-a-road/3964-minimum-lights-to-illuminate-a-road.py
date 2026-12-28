class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        L=[0]*n+[0]
        for i,j in enumerate(lights):
            if j>0:
                left=max(i-j,0)
                right=min(n-1,i+j)
                L[left]=L[left]+1
                L[right+1]-=1
        L1=[False]*n
        c=0
        for i in range(n):
            c+=L[i]
            if c>0: L1[i]=True
        c1,i=0,0
        while i<n:
            if not L1[i]:
                c1+=1
                i+=3
            else: i+=1
        return c1