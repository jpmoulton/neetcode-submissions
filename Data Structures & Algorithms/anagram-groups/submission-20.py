class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        return_array = []
        swag_dict = {}

        for swag in strs:
            key = self.calculate_key(swag)
            if key not in swag_dict:
                new_arr = [swag]
                swag_dict[key] = new_arr
            else:
                swag_dict[key].append(swag)

        return list(swag_dict.values())

    def calculate_key(self, in_str: str) -> str:
        string_key = ''.join(sorted(in_str))
        return string_key