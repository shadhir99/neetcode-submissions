class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        result = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            
            # Pops Only if Got a Warmer Day
            while stack and temperatures[i] > temperatures[stack[-1]]:
                
                previous_day = stack.pop()

                result[previous_day] = i - previous_day
            
            # Appends Current Day
            stack.append(i)
        
        return result


        