class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        subset = []
        cache = {}
        def dfs(i, j):
            if i == n and j == n:
                res.append("".join(subset))
                return
            if i < j:
                return
            if i < n:
                subset.append("(")
                dfs(i+1, j)
                subset.pop()
            if j < n:
                subset.append(")")
                dfs(i, j+1)
                subset.pop()
            return
        dfs(0, 0)
        return res
            

        