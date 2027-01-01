class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        count_str = {}

        for string in strs:
            sorted_str = tuple(sorted(string))
            if sorted_str in count_str:
                count_str[sorted_str].append(string)
            else:
                count_str[sorted_str] = [string]
        
        return [val for val in count_str.values()]



        