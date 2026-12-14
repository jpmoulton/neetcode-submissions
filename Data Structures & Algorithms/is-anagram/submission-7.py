class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        hm1 = {}
        hm2 = {}

        for i in range(len(s)):
            # First hm 
            hm1_count = hm1.get(s[i], 0) + 1
            hm1[s[i]] = hm1_count

            #second hm
            hm2_count = hm2.get(t[i], 0) + 1
            hm2[t[i]] = hm2_count

        return hm1 == hm2