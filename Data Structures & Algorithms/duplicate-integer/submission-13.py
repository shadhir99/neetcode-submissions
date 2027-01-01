class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # nums.sort()

        # for i in range(1, len(nums)):
        #     if nums[i-1] == nums[i]:
        #         return True
        
        # return False

        seen = {}

        for i in range(len(nums)):
            if nums[i] in seen:
                return True
            
            seen[nums[i]] = 1

        return False
        