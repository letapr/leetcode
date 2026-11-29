# iterate through p, calculating the best buy price for each sell price. 
# along the way track a lowest_price var which is the best buy value for any given sell point. 
# if we find a new low price, update the var

# also, we need to track the max profit, determined by the current sell price - lowest price
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        if len(prices)<2:
            return 0
        best_profit=prices[1]-prices[0]
        lowest_buy_price=prices[0]
        for i in range(0, len(prices)): 
            if prices[i]-lowest_buy_price > best_profit: # if new best price found, store
                best_profit = prices[i]-lowest_buy_price
            if prices[i] < lowest_buy_price: # if new lowest buy price found, store
                lowest_buy_price = prices[i]
                 
        return max(best_profit, 0)
        

if __name__ == "__main__":
    print(Solution().maxProfit([7,1,5,3,6,4])) # 5
    print(Solution().maxProfit([7,6,4,3,1])) # 0
    print(Solution().maxProfit([7,1,5,3,6,4,7,0,5,3,7,4])) # 7

    