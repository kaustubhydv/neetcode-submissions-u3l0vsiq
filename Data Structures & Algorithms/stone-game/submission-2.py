class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        if not piles:
            return True
        memo = {}
        def dfs(l, r):
            if (l, r) in memo:
                return memo[(l, r)]
            if l > r:
                return 0
            turn = (l-r)%2 == 1
            left = piles[l] if turn else 0
            right = piles[r] if turn else 0
            memo[(l, r)] = max(dfs(l+1, r) + left, dfs(l, r-1) + right)
            return memo[(l, r)]
        total = sum(piles)
        aliceS = dfs(0, len(piles)-1)
        bobS = total - aliceS
        return aliceS > bobS
            
        