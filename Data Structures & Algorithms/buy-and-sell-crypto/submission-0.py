class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # initiatin
        if len(prices) <= 1:
            return 0

        output = 0
        left = 0 # buy

        right = 1 # sell?

        # iteration
        # sliding window? 2 pointers?
        # so long as the element is increasing, the output is going to change
        # if the number is going down, update the buying price, number is going up, update the selling price
        # right pointer be in front of the left pointer, left pointer will update to be the lowest possible number 

        while right <= len(prices)-1:
            diff = prices[right] - prices[left]
            if diff > output:
                output = diff

            if prices[right] < prices[left]:
                left = right

            right += 1
        return output
        # [10,1,5,6,7,5,12]
        # left = 0
        # buy = 1
        # right = 5
        # sell = 7

        # compare before updating
        # decreasing --> update buy if its lower than previous, set left = right
        # increasing --> update sell if its higher than previous, right += 1

        # right pointer will keep moving forward to find the next higher value
        # left pointer will keep moving forward to find the next lower value