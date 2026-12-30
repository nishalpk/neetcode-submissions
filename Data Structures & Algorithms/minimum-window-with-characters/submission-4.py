class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if s == "":
            return s

        res,m = [-1,-1],float('infinity')
        f = {}
        for i in t:
            f[i] = 1 + f.get(i,0)

        l = 0
        have,need = 0,len(f)
        f2 = {}
        for r in range(len(s)):
            f2[s[r]] = 1 + f2.get(s[r],0)
            if s[r] in f and f2[s[r]] == f[s[r]]:
                    have+=1
            while have==need:
                if (r-l+1)<m:
                    m=r-l+1
                    res = [l,r]
                f2[s[l]] -= 1
                if s[l] in f and f2[s[l]]<f[s[l]]:
                    have-=1
                l+=1
        return s[res[0]:res[1]+1] if m!=float('infinity') else ""
                
            


