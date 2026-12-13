class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        nums.sort()
        
        mul = []
        
        l, r = 0, len(nums) - 1
        
        while l < r and len(mul) < 2:
            
            if abs(nums[l]) > abs(nums[r]):
                mul.append(nums[l])
                l += 1
            else:
                mul.append(nums[r])
                r -= 1
        
        value = 1
        
        for num in mul:
            value *= num
        
        if value < 0:
            return value * -100000
        else:
            return value * 100000
                
             