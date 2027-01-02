class Solution:
    def isValid(self, s: str) -> bool:

        stack = []

        hashmap = {')':'(', '}':'{', ']':'['}

        for c in s:

            if c in hashmap.values():

                stack.append(c)
            
            elif c in hashmap:

                if not stack or stack[-1] != hashmap[c]:

                    return False

                stack.pop()

        return stack == [] 

        