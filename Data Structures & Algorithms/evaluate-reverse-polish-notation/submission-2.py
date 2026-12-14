class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        oper_set = {"+", "-", "*", "/"}

        for i in range(len(tokens)):

            if tokens[i] not in oper_set:
                stack.append(tokens[i])
            else:
                if tokens[i] == "+":
                    val1 = int(stack.pop())
                    val2 = int(stack.pop())
                    stack.append(val1 + val2)
                elif tokens[i] == "-":
                    val1 = int(stack.pop())
                    val2 = int(stack.pop())
                    stack.append(val2 - val1)
                elif tokens[i] == "*":
                    val1 = int(stack.pop())
                    val2 = int(stack.pop())
                    stack.append(val1 * val2)
                elif tokens[i] == "/":
                    val1 = int(stack.pop())
                    val2 = int(stack.pop())
                    stack.append(val2 / val1)
        return int(stack.pop())            