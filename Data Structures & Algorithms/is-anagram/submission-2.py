class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        m, n = len(s), len(t)

        if n != m : 
            return False 

        dic1, dic2 = {}, {}

        for ind in range(n) : 
            dic1[s[ind]] = dic1.get(s[ind], 0) + 1
            dic2[t[ind]] = dic2.get(t[ind], 0) + 1
        
        return dic1 == dic2



