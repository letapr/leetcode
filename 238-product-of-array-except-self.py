# Solution: calculate prefix products on first iteration. on second iteration,
# calculate finished product as prefix product x suffic product at each position. 
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prefix_products = [1]
        for i in range(0, len(nums)-1):
            prefix_products.append(nums[i]*prefix_products[i])
            
        suffix_product=[1]
        out = []
        for i in range(len(nums) - 1, -1, -1):\
            # i=3,2,1,0            
            out.insert(0, prefix_products[i] * suffix_product[0])
            suffix_product.insert(0, nums[i]* suffix_product[0])
        return out
    
if __name__ == "__main__":
    print(Solution().productExceptSelf([1,2,3,4])) # [24,12,8,6] [24,12,4,1]  [1, 1, 2, 6]
    print(Solution().productExceptSelf([2, 3, 4, 5])) 
    print(Solution().productExceptSelf([-1,1,0,-3,3]))
