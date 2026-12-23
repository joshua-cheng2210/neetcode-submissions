class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # iterate through the list
        # for each element {[target-ele] = index}
        # if the element is in the dictionary, return the index

        # initation
        seen = dict()

        # iteration
        for index, num in enumerate(nums):
            if num in seen:
                return [seen[num], index]
            else:
                seen[target - num] = index 