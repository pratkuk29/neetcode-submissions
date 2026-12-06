class Solution:
    def minOperations(self, logs: List[str]) -> int:
        
        stack = []

        for action in logs:
            if action != "./" and action != "../":
                stack.append(action)
            
            elif action == "../" and stack:
                stack.pop()

        return len(stack)