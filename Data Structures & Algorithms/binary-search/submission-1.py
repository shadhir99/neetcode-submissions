class Solution:
    def search(self, nums: List[int], target: int) -> int:

        def binary_search(left, right):

            while left <= right:

                mid = (left + right) // 2

                if nums[mid] < target:
                    left = mid + 1
                elif nums[mid] > target:
                    right = mid - 1
                elif nums[mid] == target:
                    return mid
            
            return -1
        
        return binary_search(0, len(nums) - 1)


        