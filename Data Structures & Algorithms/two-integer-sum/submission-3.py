class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # initiation
        mem = dict() # mem[complement_number] = index

        # iteration
        for index, num in enumerate(nums):
            if num not in mem:
                mem[target - num] = index
            else:
                return [mem[num], index]
        