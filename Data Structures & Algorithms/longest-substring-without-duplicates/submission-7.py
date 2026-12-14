class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        if len(s) == 1:
            return 1

        cur_max_len = 0
        seen_set = set()
        l = 0

        for r in range(len(s)):
            #If the widnow set (the chars in the current window) contains
            # the letter at position r already, its a dupe, we need to 
            # remove the first element in the current window (l)
            # Then add one to l to change size of window (SLIDE THAT BITCH)
            while s[r] in seen_set:
                seen_set.remove(s[l])
                l = l + 1
            seen_set.add(s[r])
            cur_max_len = max(cur_max_len, r - l + 1)
        return cur_max_len

