class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int: # piles = [1,4,3,2], h = 9
        # initiation:
        maximum_rate = max(piles) # 4
        minimum_rate = 1 # 1
        lowest_rate = maximum_rate # 4

        while minimum_rate <= maximum_rate: # 1 <= 4
            middle_rate = (minimum_rate + maximum_rate) // 2 # 2
            time = 0

            for pile in piles: # [1,4,3,2] 
                time += math.ceil(pile / middle_rate)
                # if pile % middle_rate == 0:
                #     time += pile // middle_rate # time = 0 --> 1 + 2+2+1 = 6
                # else:
                #     time += (pile // middle_rate) + 1

            # rate is too low, exited given time h
            if time > h:  # 6 !> 9
                minimum_rate = middle_rate + 1 
            # rate is too much
            else: 
                maximum_rate = middle_rate - 1
                if middle_rate < lowest_rate:
                    lowest_rate = middle_rate

        return lowest_rate
                    
           
