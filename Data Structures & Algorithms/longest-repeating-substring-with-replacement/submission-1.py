class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0

        count_map = {}
        l = 0

        for r in range(len(s)):
            count_map[s[r]] = 1 + count_map.get(s[r], 0)

            # Invalid substring (the current length of the substring minus the frequency of the most common value)
            #When this shit happen we want to shrink till it is indeed valid
            # It is valid when the length of the current substring minus the frequency of the most frequent char is <= k
            # Because then we know we can replace the other characters (whatever they are) with the most freq word
            while(r - l + 1 - max(count_map.values()) > k):
                count_map[s[l]] -= 1
                l += 1
            res = max(r - l + 1, res)

        return res
