class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        if (len(s1) > len(s2)):
            return False

        s1_c = [0] * 26
        s2_c = [0] * 26
        # We now have teh fuckin count
        for c in s1:
            s1_c[ord(c) - ord('a')] += 1
        
        l = 0
        for r in range(len(s2)):
            print(f"Run: {r}")
            s2_c[ord(s2[r]) - ord('a')] += 1
            print(s2_c)
            # Check if current usbstring is valid 
            # Ony check if the substring is currently same length
            if (r-l + 1)  == len(s1):
                # If they are the same then yay its true
                if s1_c == s2_c:
                    return True
                # Else, we need to shrink the window from the left
                # Need to substract count of s[l] then increment l
                s2_c[ord(s2[l]) - ord('a')] -= 1
                l += 1
        return False



