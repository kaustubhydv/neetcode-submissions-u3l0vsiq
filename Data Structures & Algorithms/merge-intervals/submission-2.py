class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x: x[0])
        res = []
        end = -1
        i = -1
        for s, e in intervals:
            if end >= s:
                res[i][1] = max(end, e)
                end = max(end, e)
            else:
                i += 1
                end = e
                res.append([s, e])
        return res

        