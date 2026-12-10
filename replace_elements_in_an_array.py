class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        
        value_lookup = defaultdict(int) #tracks index updates

        for i in range(len(nums)):
            
            value_lookup[nums[i]] = i

        for old, new in operations:

            old_index = value_lookup[old]
            
            nums[old_index] = new

            value_lookup[new] = value_lookup.pop(old)
 

        return nums
        