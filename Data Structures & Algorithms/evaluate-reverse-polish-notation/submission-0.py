class Solution(object):
    def evalRPN(self, tokens):
        numbers_waiting = []

        for token in tokens:
            is_operator = (token in ("+", "-", "*", "/"))
            if not is_operator:
                numbers_waiting.append(int(token))
                continue

            # the top of the stack is the RIGHT side; the one under it is the LEFT side
            right_number = numbers_waiting.pop()
            left_number = numbers_waiting.pop()

            if token == "+":
                result = left_number + right_number
            elif token == "-":
                result = left_number - right_number
            elif token == "*":
                result = left_number * right_number
            else:
                # divide, then cut off the decimals toward zero (-7 / 2 -> -3, not -4)
                result = int(float(left_number) / right_number)

            numbers_waiting.append(result)

        final_answer = numbers_waiting[0]
        return final_answer