# Evaluate Reverse Polish Notation (Medium)
# https://neetcode.io/problems/evaluate-reverse-polish-notation/question

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for ch in tokens:
            if ch == "+":
                stack.append(stack.pop() + stack.pop())
            elif ch == "-":
                stack.append(-stack.pop() + stack.pop())
            elif ch == "*":
                stack.append(stack.pop() * stack.pop())
            elif ch == "/":
                x, y = stack.pop(), stack.pop()
                stack.append(int(y / x))
            else:
                stack.append(int(ch))
        return stack[0]
