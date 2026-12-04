class Solution:
    def isPalindrome(self, s: str) -> bool:
        # initiation
        left = 0
        right = len(s) - 1
        
        # iteration
        while left < right:
            if s[left].isalnum() and s[right].isalnum() and s[left].lower() == s[right].lower():
                left += 1
                right -= 1
            elif s[left].isalnum() and s[right].isalnum() and s[left].lower() != s[right].lower():
                return False
            if not s[left].isalnum():
                left += 1
            if not s[right].isalnum():
                right -= 1

        return True
        