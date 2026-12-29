class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0]*len(temperatures)
        curr = []
        for i, val in enumerate(temperatures):
            while curr and val > curr[-1][0]:
                temp = curr.pop()
                res[temp[1]] = i - temp[1]
            curr.append([val, i])
        return res
        


        