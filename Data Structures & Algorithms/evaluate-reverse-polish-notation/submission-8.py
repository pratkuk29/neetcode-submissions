class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack= []
        op_answer = -1000

        for string in tokens:
            if string == "+" or string == "-" or string == "*" or string == "/":
                first = stack.pop()
                second = stack.pop()

                if string == "+":
                    op_answer = first + second

                elif string == "*":
                    op_answer = first * second

                elif string == "-":
                    op_answer = second - first

                elif string == "/":
                    op_answer = int(second / first)

                print(op_answer)
                stack.append(op_answer)

            else:
                stack.append(int(string))
        
        if op_answer == -1000:
            return stack.pop()

        return op_answer