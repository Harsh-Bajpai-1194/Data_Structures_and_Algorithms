import heapq
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        adj = [[] for i in range(n + 1)]
        for u, v, w in times:
            adj[u].append((v, w))
        dist = [float('inf')] * (n + 1)
        dist[k] = 0
        pq = [(0, k)]
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))
        res = max(dist[1:])
        return res if res != float('inf') else -1
        
class Solution1(object):
    def networkDelayTime(self, times, n, k):
        """
        :type times: List[List[int]]
        :type n: int
        :type k: int
        :rtype: int
        """
        adj=[[] for i in range(n+1)]
        for u,v,w in times:
            adj[u].append((v,w))
        dist=[float('inf')]*(n+1)
        dist[k]=0
        def dfs(k,time):
            for ngh , w in adj[k]:
                new=time+w
                if new<dist[ngh]:
                    dist[ngh]=new
                    dfs(ngh,new)
        dfs(k,0)
        print(dist)
        res=max(dist[1:])
        if res!=float('inf'):
            return res
        else:
            return -1