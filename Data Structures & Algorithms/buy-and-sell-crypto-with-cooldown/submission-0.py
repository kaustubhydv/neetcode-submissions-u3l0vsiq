class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo = {}
        def dfs(i, value):
            if (i, value) in memo:
                return memo[(i, value)]
            if i >= len(prices):
                return 0
            if not value and i == len(prices)-1:
                return 0
            if value :
                maxP = prices[i] + dfs(i+2, False)
                maxP = max(maxP, dfs(i+1, True))
            else:
                maxP = -prices[i] + dfs(i+1, True)
                maxP = max(maxP, dfs(i+1, False))
            memo[(i, value)] = maxP
            return maxP
        return dfs(0, False)


        