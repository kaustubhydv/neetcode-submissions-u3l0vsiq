class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        l, r = 0, len(s1)-1
        count1 = {}
        for ch in s1:
            if ch in count1:
                count1[ch] += 1
            else:
                count1[ch] = 1
        count2 = {}
        for ch in s2[l:r+1]:
            if ch in count2:
                count2[ch] += 1
            else:
                count2[ch] = 1
        while True:
            if count1 == count2:
                return True
            else:
                count2[s2[l]] -= 1
                if count2[s2[l]] == 0:
                    count2.pop(s2[l])
                l += 1
                r += 1
                if r == len(s2):
                    return False
                if s2[r] in count2:
                    count2[s2[r]] += 1
                else:
                    count2[s2[r]] = 1



            

        
        