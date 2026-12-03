# Implement method with calculates result of math operations accepting strings like "4+5-1*2+5/2", "10-3.5*2", "(10-3.5)*2" and returns the result as a float.
#
# solution is based on the Shunting Yard algorithm to convert infix expressions to Reverse Polish Notation (RPN) and then evaluate the RPN.
# created by VS Code Copilot


def calculate_math_expression(expression):
    rpn = to_rpn(expression)
    return evaluate_rpn(rpn)

def to_rpn(expression):
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2}
    output = []
    operators = []

    i = 0
    while i < len(expression):
        char = expression[i]

        if char.isdigit():
            num = char
            while i + 1 < len(expression) and expression[i + 1].isdigit():
                i += 1
                num += expression[i]
            output.append(num)
        elif char in precedence:
            while (operators and operators[-1] in precedence and
                   precedence[operators[-1]] >= precedence[char]):
                output.append(operators.pop())
            operators.append(char)
        i += 1

    while operators:
        output.append(operators.pop())

    print(f"RPN of '{expression}' is: {output}")
    return output

def evaluate_rpn(rpn):
    stack = []
    for token in rpn:
        if token.isdigit():
            stack.append(int(token))
        else:
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                stack.append(a / b)
    return stack[0]

def test_driver(expression, expected_result):
    result = calculate_math_expression(expression)
    print(f"Result of '{expression}' is: {result}")
    assert result == expected_result, f"Expected {expected_result}, but got {result}"
    print(f"Test passed for expression '{expression}' with expected result {expected_result}.")

#test_driver("4+5-1*2+5/2", 9.5)
test_driver("10-3.5*2", 3.0)
