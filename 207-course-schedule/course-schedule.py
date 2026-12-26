from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph={i:[] for i in range(numCourses)}
        indegree=[0]*numCourses

        for numCourse,prerequisite in prerequisites:
            graph[prerequisite].append(numCourse)
            indegree[numCourse]+=1
        queue=deque()
        for node in range(numCourses):
            if indegree[node]==0:
                queue.append(node)
        completed=0

        while queue:
            node=queue.popleft()
            completed+=1

            for neighbour in graph[node]:
                indegree[neighbour]-=1
                if indegree[neighbour]==0:
                    queue.append(neighbour)
        return completed==numCourses
        