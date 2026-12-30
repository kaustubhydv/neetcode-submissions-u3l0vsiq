class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        cache = {}
        def dfs(i, hold):
            if i >= len(prices):
                return 0
            if (i, hold) in cache:
                return cache[(i, hold)]
            curr = dfs(i+1, hold)
            if hold:
                curr = max(curr, dfs(i+2, False)+prices[i])
            else:
                curr = max(curr, dfs(i+1, True)-prices[i])
            cache[(i, hold)] = curr
            return curr
        return dfs(0, False)
        
            



        