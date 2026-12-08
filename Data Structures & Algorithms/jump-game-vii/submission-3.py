class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        if s[len(s)-1] == '1':
            return False
        q = deque([0])
        farthest = 0
        while q:
            idx = q.popleft()
            strt = max(idx+minJump, farthest+1)
            for i in range(strt, min(idx+maxJump+1, len(s))):
                if s[i] == '0':
                    q.append(i)
                if i == len(s)-1:
                    return True
            farthest = idx+maxJump
        return False
        