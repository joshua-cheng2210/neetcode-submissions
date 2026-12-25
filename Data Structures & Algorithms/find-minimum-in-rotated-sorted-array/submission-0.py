class Solution:
    def findMin(self, nums: List[int]) -> int:
        # if it is rotates. nums[0] > nums[-1]
        # [3,4,5,6,1,2] L=3, m=5, r=2 --> move left pointer to middle
        # [6,1,2] L=6, m=1, r=2 --> move right pointer to middle

        # [1,2,3,4,5,6,7] L=1, m=4, r=7 --> move right pointer to middle
        # [1,2,3] L=1, m=2, r=3 --> move right pointer to middle
        # [1,2] L=1, m=1, r=2 --> move right pointer to middle

        # [5,6,7,8,1,2,3,4]
        # l=5, m=7, r=4 --> since m > r, move left to middle
        # l=8, m=2, r=4 --> since m < r, move right to middle
        # l=8, m=8, r=1 --> since m < r, move right to middle

        # initiation
        left = 0
        right = len(nums)-1

        # iteration
        while left <= right:
            middle = (left + right) // 2
            print(left, middle, right)
            if right - left <= 2:
                return min(nums[left: right+1])

            if nums[middle] > nums[right]:
                left = middle
            else:
                right = middle
