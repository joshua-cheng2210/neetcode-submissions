class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # [3,4,5,6]
        # store in dictinary dict[target - item] = index
        # time complexity: O(n)
        # space complexi: O(n)

        # initiation
        memory = dict()

        # iteration
        for index, value in enumerate(nums): #[3,4,5,6] index = 0-->1, value = 3-->4
            if value not in memory:
                memory[target-value] = index # {7-3=4:0}
                # store it
            else:
                return [memory[value], index] 
                # return it []
