class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n=len(isConnected)
        parent=list(range(n))
        size=[1]*n
        count=n
        def find(x):
            if parent[x]==x:
                return x
            parent[x]=find(parent[x])
            return parent[x]
        def union(a,b):
            nonlocal count
            root_a,root_b=find(a),find(b)
            if root_a==root_b:
                return
            if size[root_a]<size[root_b]:
                root_a,root_b=root_b,root_a
            
            parent[root_b]=root_a
            size[root_a]+=size[root_b]
            count-=1
        
        for i in range(n):
            for j in range(i+1,n):
                if  isConnected[i][j]==1:
                    union(i,j)
        return count
        