class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        
        nums.sort()
        target = 0
        result = []

        for i in range(len(nums)):

            if nums[i] > 0:
                break
            
            if i > 0 and nums[i] == nums[i-1]:
                continue
            
            j = i + 1
            k = len(nums) - 1

            while j < k:
                
                threeSum = nums[i] + nums[j] + nums[k]

                if target < threeSum:
                    k -= 1
                elif target > threeSum:
                    j += 1
                else:
                    result.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1
                    while j < k and nums[j] == nums[j-1]:
                        j += 1
                    
        return result
        