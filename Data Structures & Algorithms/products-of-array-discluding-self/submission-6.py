class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # bruteforce 1
        # multiply all num and then divide each element O(n)
        # bruteforce 2
        # for each element, multiply all the other element O(n^2)

        # [1,2,4,6]
        # [1, 1x2, 1x2x4, 1x2x4x6]: left to right
        # [1x2x4x6, 2x4x6, 4x6, 6]: right to left
        # [2x4x6, 1 x 4x6, 1x2 x 6, 1x2x4] : output

        # initiation
        left_to_right = [0] * len(nums)
        right_to_left = [0] * len(nums)
        output = [0] * len(nums)

        # iteration
        left_to_right[0] = nums[0]
        for index in range(1, len(nums)):
            left_to_right[index] = left_to_right[index-1] * nums[index]


        right_to_left[-1] = nums[-1]
        for index in range(len(nums)-2, -1, -1):
            right_to_left[index] = right_to_left[index+1] * nums[index]

        # output
        output[0] = right_to_left[1]
        output[-1] = left_to_right[-2]
        for index in range(1, len(nums)-1):
            output[index] = left_to_right[index-1] * right_to_left[index+1]

        return output


    

        