class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        s1_counter = Counter(s1)
        s1_len = len(s1)

        for i in range(len(s2)):
            s2_counter = Counter(s2[i : i + s1_len])

            if s1_counter == s2_counter:
                return True
        
        return False





        