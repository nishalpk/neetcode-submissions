class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 1
        if len(s)<=1:
            return len(s)
        
        l,r = 0,1

        se = set()
        se.add(s[l])

        while l<=r and r<len(s):
            while s[r] in se:
                se.remove(s[l])
                l +=1
            se.add(s[r])
            res = max(res,len(se))
            r+=1
        return res