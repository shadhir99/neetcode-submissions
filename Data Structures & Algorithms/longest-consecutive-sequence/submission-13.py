class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        max_seq = 0

        nums = set(nums)

        for num in nums:

            count = 1

            if num - 1 in nums:

                continue
            
            while num + count in nums:

                count += 1

            max_seq = max(max_seq, count)
        
        return max_seq
        