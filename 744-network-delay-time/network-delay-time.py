import heapq
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        graph={i:[] for i in range(n+1)}

        for u,v,w in times:
            graph[u].append((v,w))
        
        dist=[float('inf')]*(n+1)
        dist[k]=0
        heap=[(0,k)]

        while heap:
            distance,node=heapq.heappop(heap)
            if distance>dist[node]:
                continue
            
            for neighbour,weight in graph[node]:
                new_distance=distance+weight
                if new_distance<dist[neighbour]:
                    dist[neighbour]=new_distance
                    heapq.heappush(heap,(new_distance,neighbour))
            
        
        if float('inf') in dist[1:]:
            return -1
        
        return max(dist[1:])

