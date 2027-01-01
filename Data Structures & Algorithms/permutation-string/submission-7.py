class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        s1_sorted = sorted(s1)

        len_s1 = len(s1)

        for i in range(len(s2)):
            s2_sorted = sorted(s2[i : i + len_s1])

            if s1_sorted == s2_sorted:
                return True
        
        return False
        