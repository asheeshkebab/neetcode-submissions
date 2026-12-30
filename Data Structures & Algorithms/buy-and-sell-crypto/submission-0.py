class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #we want to buy low and sell high
        # we could find the min and find the max, execute trade
        #if min < max
        # the problem is if there are sub trades which could still
        # be very profitable

        max = 0
        min = prices[0]
        maxProfit = 0

        for i in range(len(prices)):

            if prices[i] < min:
                min = prices[i]
            else:
                if prices[i] - min > maxProfit:
                    maxProfit = prices[i] - min
        
        return maxProfit

        

            
        
        return maxProfit
        



        