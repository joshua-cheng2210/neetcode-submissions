class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # [2,20,4,10,3,4,5]
        # num = 2
        # is there num -1? and is there a number +1?
        # convert this list into a set 

        # initiation
        set_nums = set(nums)
        counter = 0

        # iteration
        for num in set_nums:
            if num - 1 in set_nums:
                continue
            else:
                temp = num
                temp_counter = 1 # [-4,-3,-2,-1, 0, 1,2,3, 7,8,9,10]
                while temp+1 in set_nums:
                    temp_counter += 1
                    temp += 1
                if temp_counter > counter:
                    counter = temp_counter

        return counter
                     

