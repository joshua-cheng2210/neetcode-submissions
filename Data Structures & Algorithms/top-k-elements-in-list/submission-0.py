class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # initiation
        seen = dict() # seen[value] = counter
        res = []

        # iteration
        for index, value in enumerate(nums):
            if value not in seen:
                seen[value] = 1
            else:
                seen[value] = seen.get(value) + 1

        for i in range(k):
            largest_val = max(seen, key=seen.get)
            res.append(largest_val)
            seen.pop(largest_val)
        
        return res
