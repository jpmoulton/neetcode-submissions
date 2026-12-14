class Solution:
    def isPalindrome(self, s: str) -> bool:
        #clean up the string only alpha numeric characters stay
        clean_string = "".join(char.lower() for char in s if char.isalnum())
        print(clean_string)
        start_index = 0
        end_index = len(clean_string) -1

        while (start_index < end_index):
            if clean_string[start_index] != clean_string[end_index]:
                print(clean_string[start_index])
                print(clean_string[end_index])
                return False
            start_index += 1
            end_index -= 1
        return True
            
