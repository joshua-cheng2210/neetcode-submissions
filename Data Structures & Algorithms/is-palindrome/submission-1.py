class Solution:
    def isPalindrome(self, s: str) -> bool:
        # initation
        start_index = 0
        end_index = len(s) - 1

        # iteration
        while end_index >= start_index:
            while not s[end_index].isdigit() and not s[end_index].isalpha():
                end_index -= 1
                if end_index < start_index:
                    return True

            while not s[start_index].isdigit() and not s[start_index].isalpha():
                start_index += 1
                if end_index < start_index:
                    return True

            print(f"start_index: {start_index}, start_char: {s[start_index]}, end_index: {end_index}, end_char: {s[end_index]}")
            if s[end_index].lower() != s[start_index].lower():
                return False

            end_index -= 1
            start_index += 1
            
        return True
