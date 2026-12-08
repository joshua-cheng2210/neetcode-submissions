class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # 2 pointers: left and right --> movign closer to each other towards the cener
        # question: how do we decide to move which pointer?
        # idea 1: 2 iterations. 1) starting from the left pointer, we try to find if there is a complement number from the right pointer 2) starting from the right pointer, we try to find if there is a complement from the left pointer. 

        # time complexity: O(n)
        # space complexity: O(1)

        # initiation:
        left = 0
        right = len(numbers) - 1

        # iteration
        while left < right:
            complement = target - numbers[left]
            if numbers[right] == complement:
                return [left+1, right+1]
            elif numbers[right] > complement:
                right -= 1
            else:
                left += 1

        # initiation:
        left = 0
        right = len(numbers) - 1

        # iteration
        while left < right:
            complement = target - numbers[right]
            if numbers[left] == complement:
                return [left+1, right+1]
            elif numbers[left] < complement:
                left += 1
            else:
                right -= 1


        