class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n-1:
            return False
        par = {}
        rank = {}
        for i in range(n):
            par[i] = i
            rank[i] = 1
        def find(n):
            while par[n] != n:
                par[n] = par[par[n]]
                n = par[par[n]]
            return n
        def union(n1, n2):
            p1, p2 = find(n1), find(n2)
            if p1 == p2:
                return False
            if rank[p1] > rank[p2]:
                par[p2] = p1
            elif rank[p1] < rank[p2]:
                par[p1] = p2
            else:
                par[p1] = p2
                rank[p2] += 1
            return True
        
        for x, y in edges:
            if not union(x, y):
                return False
        return True
        



        