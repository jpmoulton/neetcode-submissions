class Solution:

    def encode(self, strs: List[str]) -> str:
        encode_arr = []
        for string in strs:
            str_len = str(len(string))
            # Amount of digits in the number corresponding the length of the encode string
            num_digits_len = str(len(str(len(string))))

            encode_arr.append(num_digits_len)
            encode_arr.append(str_len)
            encode_arr.append(string)
        
        encode_str = "".join(encode_arr)
        return encode_str

    def decode(self, s: str) -> List[str]:
        ret_array = []
        str_pos = 0
        test = 0
        while(str_pos < len(s)):
            cur_delim_len = int(s[str_pos])
            str_length_arr = []
            str_pos += 1
            string_len_int = int(s[str_pos:str_pos + cur_delim_len])
            str_pos += cur_delim_len
            cur_word = []
            end_pos = str_pos + string_len_int

            cur_word = s[str_pos:end_pos]
            
            ret_array.append(cur_word)
            str_pos = end_pos
        return ret_array
