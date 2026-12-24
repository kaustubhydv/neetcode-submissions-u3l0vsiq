class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        currSum = 0
        res = 0
        for n in nums:
            currSum = max(0, currSum+n)
            res = max(res, currSum)
        return res if res != 0 else max(nums)
        