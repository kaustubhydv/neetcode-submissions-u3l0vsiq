class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        q = deque(people)
        res = 0
        while q:
            heavy = q.pop()
            if q and heavy + q[0] <= limit:
                q.popleft()
            res += 1
        return res
        
        