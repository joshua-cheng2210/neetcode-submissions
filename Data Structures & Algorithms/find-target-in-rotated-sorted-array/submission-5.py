class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # [3,4,5,6,1,2], 
        # l=3, m=5, r=2 --> since m>t & m>r --> move left to middle 
        # l=6, m=1, r=2 --> 

        # [3,5,6,0,1,2]
        # l=3, m=6, r=2, t=4 --> since m>t & m>r & l<t--> move left to middle # tips: check if its in the first half

        # [3,5,6,0,1,2]
        # l=3, m=6, r=2, t=4 --> since m>t & m>r & l<t--> move left to middle # tips: check if its in the first half

        #[5,6,7,8,9,10,0,1,2,3,4]
        # l=5,m=10,r=4 t=0 --> l<m,m>t, t<r --> left to middle
        # l=5,m=10,r=4 t=8 --> l<m, t<m --> right to middle
        # l=5,m=0,r=4 t=1 --> m<r, m<t, t<r --> left to middle
        # l=5,m=0,r=4 t=10 --> m<r, m<t, t>r --> right to middle
        # l=0,m=2,r=4 t=3 --> 



        # initiation
        left = 0
        right = len(nums)-1

        # iteration
        while left <= right: # [3,5,6,0,1,2], t=4, l=3, m=6,r=2 --> l=3, m=3,r=5
            middle = (left + right) // 2
            print(left, middle, right)

            if nums[middle] == target:
                return middle
            elif nums[left] <= nums[middle]:
                if nums[left] <= target and target <= nums[middle]:
                    right = middle - 1
                else:
                    left = middle + 1
            else:
                if nums[middle] <= target and target <= nums[right]:
                    left = middle + 1
                else:
                    right = middle - 1
            # if len(nums[left: right+1]) <= 3:
            #     if target in nums[left: right+1]:
            #         return left + nums[left: right+1].index(target) if target in nums[left: right+1] else -1

        return -1