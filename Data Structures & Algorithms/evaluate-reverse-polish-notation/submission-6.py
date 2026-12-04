import operator
from typing import List


class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operands = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": lambda a, b: int(a / b),
        }

        stack = []

        for token in tokens:
            if token in operands:
                b = stack.pop()
                a = stack.pop()

                result = operands[token](a, b)
                stack.append(result)
            else:
                stack.append(int(token))

        return stack.pop()


solution = Solution()
