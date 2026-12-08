class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # bruteforce
        # time complexity O(n^3)
        # space complexity O(1)

        # one pass:
        # go through the list once. remember the sum of the remaining number.
        # find the sum of the remaining number formthe other 2 indexes. -- how?

        # sort the list
        # have 2 pointers: left, middle and right pointer? middle and right will iterate towards each other

        # initialization
        res = set()
        left = 0
        middle = 1
        right = len(nums) - 1
        nums = sorted(nums)

        # iterations
        for index, num in enumerate(nums[:-2]): # index is left # iterate till the 3rd last item of the list
            target = 0 - nums[index]
            middle = index + 1
            right = len(nums) - 1

            while middle < right:
                # print(f"nums[{index}]: {nums[index]}, nums[{middle}]: {nums[middle]}, nums[{right}]: {nums[right]}")
                value = nums[middle] + nums[right]

                if value == target:
                    # print(f"^^^")
                    res.add((nums[index], nums[middle], nums[right])) 
                    middle += 1
                elif value > target:
                    right -= 1
                else:
                    middle += 1

        # return
        return [list(x) for x in res]

        

        