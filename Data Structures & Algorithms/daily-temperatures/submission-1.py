class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)

        for ind, temp in enumerate(temperatures):
            
            while stack and temperatures[stack[-1]] < temp:
                res = ind - stack[-1]
                result[stack[-1]] = res
                stack.pop()
            
            stack.append(ind)
        return result



            
                