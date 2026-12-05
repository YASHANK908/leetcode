class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key=lambda x:x[1])
        arrows=1
        arrow=points[0][1]
        for current in points[1:]:
            if current[0]<=arrow:
                continue
            else:
                arrows+=1
                arrow=current[1]
        return arrows
        