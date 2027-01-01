class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        max_count = 0

        left = 0

        max_freq = 0

        count_dict = {}

        for right in range(len(s)):

            count_dict[s[right]] = 1 + count_dict.get(s[right], 0)

            max_freq = max(max_freq, count_dict[s[right]])

            while (right - left + 1) - max_freq > k:
                count_dict[s[left]] -= 1
                left += 1
            
            max_count = max(max_count, right - left + 1)
        
        return max_count

                


        