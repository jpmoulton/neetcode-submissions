class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        ret_map = defaultdict(list)

        for s in strs:
            count = [0] * 26 # Create the array that has 26 indicies
            for c in s:
                # ord converts to interger for character code (i.e, a = 97)
                count[ord(c) - ord('a')] += 1
            ret_map[tuple(count)].append(s)
        return list(ret_map.values())