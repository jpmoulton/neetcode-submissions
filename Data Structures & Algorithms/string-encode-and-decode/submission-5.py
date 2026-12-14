class Solution:

    def encode(self, strs: List[str]) -> str:
        
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        ret_array = []
        str_pos = 0
        while str_pos < len(s):
            cur_pos = str_pos

            while s[cur_pos] != "#":
                cur_pos += 1

            str_len = int(s[str_pos : cur_pos])
            ret_array.append(s[cur_pos + 1 : cur_pos + 1 + str_len])

            str_pos = cur_pos + str_len + 1

        print(ret_array)
        return ret_array
