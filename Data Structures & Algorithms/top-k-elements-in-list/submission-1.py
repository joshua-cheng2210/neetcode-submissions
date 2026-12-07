class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # dict {nums : #count}
        # iterate --> store them in dict
        # output : sort the dictionary. labda funciton

        # time complexity: O(n)
        # space complexdity: O(n)

        # initiation
        seen = dict()

        # iteration
        for num in nums:
            if num not in seen:
                seen[num] = 1
            else:
                seen[num] += 1

        # output
        seen = sorted(seen, key = lambda x: seen[x], reverse = True)
        return seen[:k]

