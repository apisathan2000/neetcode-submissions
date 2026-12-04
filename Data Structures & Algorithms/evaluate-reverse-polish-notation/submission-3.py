import operator
from typing import List


class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        evalArray = []
        operands = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": operator.truediv,
        }

        for x in tokens:
            if len(evalArray) == 0:
                evalArray.append(x)
            if x in operands:
                a = int(evalArray[-2])
                b = int(evalArray[-1])
                evalArray.pop()
                evalArray.pop()

                result = operands[x](a, b)
                evalArray.append(result)

            else:
                evalArray.append(x)

        return int(evalArray[-1])