class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        for i in range(len(nums)):
            sub = target - nums[i]
            if sub in nums and nums.index(sub) != i:
                return sorted([i, nums.index(sub)])
        
        return []