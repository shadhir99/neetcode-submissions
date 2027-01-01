class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        import re
        
        #s = re.sub(r'[^a-zA-Z0-9]', '', s).lower()

        new_s = ''
        for c in s.lower():
            if c.isalnum():
                new_s += c

        l = 0
        r = len(new_s) - 1

        while l < r:

            if new_s[l] == new_s[r]:
                l += 1
                r -= 1
            else:
                return False

        return True
       
        #return s == s[::-1]