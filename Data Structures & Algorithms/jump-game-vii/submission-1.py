class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        if s[len(s)-1] == '1':
            return False
        memo = {}
        def dfs(i):
            if i in memo:
                return memo[i]
            if i == len(s)-1:
                return True
            val = False
            for j in range(min(i+maxJump, len(s)-1), i+minJump-1, -1):
                if s[j] == '0':
                    val = val or dfs(j)
                if val:
                    memo[i] = True
                    return memo[i]
            memo[i] = False
            return memo[i]
        return dfs(0)
        