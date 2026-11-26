# Solution: iterate through list with start and end pointers. if we find a new 
# optimal buy value we should update the start pointer. if we find a new 
# optimal sell value we should update the end pointer. 
# cases: if we find a new lowest value from the right side, we cannot determine
# it to be new optimal byuy value until we then find a new sell value which 
# is an improvement from previous out. handle negative o 

# track: output (profit), start pointer loc, end ptr loc. 
# conditions to inc: if o > Out, inc right ptr. if Out < o, inc right ptr. 

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        i,j=0,2
        best_profit=prices[1]-prices[0]
        while(j<len(prices) and i<j):
            if prices[j]-prices[i]> best_profit:
                best_profit=prices[j]-prices[i]
                i+=1
            elif j-i==1:
                j+=1
            else: 
                j+=1
        return max(best_profit, 0)
        

if __name__ == "__main__":
    print(Solution().maxProfit([7,1,5,3,6,4]))
    print(Solution().maxProfit([7,6,4,3,1]))
    print(Solution().maxProfit([7,1,5,3,6,4,7,0,5,3,7,4]))

    