class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # initiation
        left = 0
        right = len(nums) - 1

        # iteration
        while right >= left:
            middle = (right + left) // 2
            print(left, middle, right)
            if nums[middle] == target:
                return middle
            elif nums[middle] > target:
                right = middle - 1
            else:
                left = middle + 1

        return -1