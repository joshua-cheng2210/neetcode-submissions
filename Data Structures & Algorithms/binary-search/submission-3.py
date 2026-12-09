class Solution:
    def search(self, nums: List[int], target: int) -> int: # [-1,0,2,4,6,8], target = 9
        # initiation
        left = 0
        right = len(nums)-1 # 5

        # iteration
        while left <= right:
            mid = (left + right) // 2 # 5 + 5 // 2 = 5

            if nums[mid] == target: # nums[5] != 9 
                return mid
            elif nums[mid] < target:
                left = mid + 1# 3
            else:
                right = mid - 1

        return -1

        