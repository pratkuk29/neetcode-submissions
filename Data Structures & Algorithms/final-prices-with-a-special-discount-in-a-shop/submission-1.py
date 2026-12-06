class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        
        #initialize stack with first num
        stack = []
        result = prices[:]

        for i, price in enumerate(prices):
            while stack and prices[i] <= prices[stack[-1]]: #iterates through all things in the stack that are more than the current prices[i], the pop makes it iterate
                prev_i = stack.pop()
                result[prev_i] = prices[prev_i] - prices[i]

            stack.append(i) 

        return result
