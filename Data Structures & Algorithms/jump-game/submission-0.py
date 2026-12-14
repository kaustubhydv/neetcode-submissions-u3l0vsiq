class Solution:
    def canJump(self, nums: List[int]) -> bool:
        memo = {}
        def dfs(i):
            if i in memo:
                return memo[i]
            if i == len(nums)-1:
                memo[i] = True
                return memo[i]
            for j in range(1, nums[i]+1):
                if i+j >= len(nums):
                    break
                if dfs(i+j):
                    memo[i] = True
                    return memo[i]
            memo[i] = False
            return memo[i]
        return dfs(0)

        