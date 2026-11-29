# optimization: now loop through nums once. havbe output array, multioply each number in place. 
# still terrible, O(n^2).  

# calculate prefix products
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prefix_products = [1]
        for i in range(1, len(nums)):
            prefix_products.append(nums[i]*prefix_products[i-1])
        return prefix_products
    
if __name__ == "__main__":
    print(Solution().productExceptSelf([1,2,3,4])) # [1,1,1,1] [2,1,2,2] [6,3,2,6] [24,12,8,6]
    print(Solution().productExceptSelf([2, 3, 4, 5])) # [1,1,1,1] [2,1,2,2] [6,3,2,6] [24,12,8,6]
    print(Solution().productExceptSelf([-1,1,0,-3,3]))
