class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]: # [24,21,20,23,24,29,27]
        # stack (value, index)
        # initiation
        seen = [(temperatures[0], 0)] # [(24, 0), (23, 3)]
        res = [0]*len(temperatures) # 

        # iteration
        for index, value in enumerate(temperatures[1:], start=1): # 3, 23
            if value <= seen[-1][0]: # 23 !<= 20
                seen.append((value, index)) 
            else:
                while len(seen) > 0 and value > seen[-1][0]: # 1 > 1 and 23 !> 24
                    res[seen[-1][1]] = index - seen[-1][1] # res[2] = 3-2
                    seen.pop()
                seen.append((value, index))

        return res
            

        