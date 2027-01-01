class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # return sorted(s) == sorted(t)

        # from collections import Counter

        # s_counter = Counter(s)
        # t_counter = Counter(t)
        
        # return s_counter == t_counter

        # if len(s) != len(t):
        #     return False

        # s_map = {}
        # t_map = {}

        # for i in range(len(s)):
        #     s_map[s[i]] = 1 + s_map.get(s[i], 0)
        #     t_map[t[i]] = 1 + t_map.get(t[i], 0)
        
        # return s_map == t_map

        if len(s) != len(t):
            return False

        count = [0] * 26

        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1
        
        return count == [0] * 26

        