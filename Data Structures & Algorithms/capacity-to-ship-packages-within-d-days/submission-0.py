class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        if not weights:
            return -1
        if days <= 0:
            return -1
        l = 1
        r = sum(weights)

        def calcDay(i):
            days = 1
            curr = 0
            for wei in weights:
                if i < wei:
                    return None
                curr += wei
                if curr > i:
                    curr = wei
                    days += 1
            return days

        while l <= r:
            mid = (l+r)//2
            val = calcDay(mid)
            if val and val <= days:
                r = mid-1
            else:
                l = mid+1
        return l



        