class Solution:
    def isAnagram(self, s: str, t: str) -> bool: # 
        # # dictionary {character : # char, ...} +1, iterating 2nd string -1 
        # # time complexity: O(n+m)
        # # space complexity: O(n)

        # # initiation
        # seen = dict()

        # # iteration
        # for char in s: # s = xx, seen = {x:2}
        #     if char not in seen:
        #         seen[char] = 1 
        #     else:
        #         seen[char] += 1

        # for char in t: # x
        #     if char not in seen:
        #         return False
        #     else:
        #         seen[char] -= 1
        #         if seen[char] < 0:
        #             return False

        # # output
        # for key, value in seen.items():
        #     if value != 0:
        #         return False
        # return True

        return sorted(s) == sorted(t)

