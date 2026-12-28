class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n=len(points)

        heap=[(0,0)]
        visited=set()
        total=0

        while heap:
            cost,node=heapq.heappop(heap)
            if node in visited:
                continue
            visited.add(node)
            total+=cost
            if len(visited)==n:
                return total
            x1,y1=points[node]
            for neighbour in range(n):
                if neighbour not in visited:
                    x2,y2=points[neighbour]
                    distance=abs(x1-x2)+abs(y1-y2)
                    heapq.heappush(heap,(distance,neighbour))
        return total
            
        