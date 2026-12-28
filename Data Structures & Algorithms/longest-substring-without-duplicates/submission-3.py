class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int: # s="abcabcbb"
        # initiation
        left = 0
        right = 0
        seen = set() # {b,c}
        output = 0

        # iteration
        while right <= len(s) - 1: # right 0 --> 7: 4 , left = 1
            # print(right, seen)
            if s[right] not in seen:
                seen.add(s[right])
                right += 1
            else:
                diff = right - left # 3
                output = max(diff, output) # 3
                seen.remove(s[left])
                left += 1
            # print(right-1, seen)

        output = max(output, right - left)

        return output


# Input: s = "zxyzxyz"

# Output: 3

# left = 1
# right = 2
# seen = {z, x, y} 
# output = 0

# iteration: add char in seen if not in seen --> {if seen, output = right - left if output > diff --> if seen remove s[left] from seen --> left += 1}