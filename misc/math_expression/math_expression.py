# Implement method with calculates result of math operations accepting strings like "4+5-1*2+5/2" and returns the result as a float.

def calculate_math_expression(expression):
    # Remove whitespace from the expression
    expression = expression.replace(" ", "")

    lvalue = None
    rvalue = None
    operator = None 
    md_operator = None

    state = "start"
    pos = 0
    while pos < len(expression):
        char = expression[pos]

        if state == "start":
            lvalue, pos = extract_number(expression, pos)
            state = "lvalue"

        elif state == "lvalue": # 2
            if char in "+-":
                operator = char
                pos += 1
                state = "as_operator"
            elif char in "*/":
                operator = char
                pos += 1
                state = "md_operator"
            else:
                raise ValueError(f"Expected an operator at position {pos} in expression: {expression}")

        elif state == "as_operator": # 2+
            rvalue, pos = extract_number(expression, pos)
            state = "as_rvalue"

        elif state == "md_operator": # 2*
            rvalue, pos = extract_number(expression, pos)
            lvalue = lvalue * rvalue if operator == "*" else lvalue / rvalue
            state = "lvalue"

        elif state == "as_rvalue": # 2+3
            if char in "+-":
                lvalue = lvalue + rvalue if operator == "+" else lvalue - rvalue
                operator = char
                pos += 1
                state = "as_operator"
            elif char in "*/":
                md_operator = char
                pos += 1
                state = "as_rvalue_md_operator"
            else:
                raise ValueError(f"Expected an operator at position {pos} in expression: {expression}")

        elif state == "as_rvalue_md_operator": # 2+3*
            number, pos = extract_number(expression, pos)
            rvalue = rvalue * number if md_operator == "*" else rvalue / number
            lvalue = lvalue + rvalue if operator == "+" else lvalue - rvalue
            state = "lvalue"

    return lvalue

def extract_number(expression, pos):
    start = pos
    while pos < len(expression) and (expression[pos].isdigit() or expression[pos] == "."):
        pos += 1

    if start == pos:
        raise ValueError(f"Expected a number at position {pos} in expression: {expression}")

    num_str = expression[start:pos]
    try:
        return float(num_str), pos
    except ValueError as exc:
        raise ValueError(f"Invalid number '{num_str}' in expression: {expression}") from exc

def test_driver(expression, expected_result):
    result = calculate_math_expression(expression)
    print(f"Result of '{expression}' is: {result}")
    assert result == expected_result, f"Expected {expected_result}, but got {result}"
    print(f"Test passed for expression '{expression}' with expected result {expected_result}.")

test_driver("4+5-1*2+5/2", 9.5)
test_driver("10-3.5*2", 3.0)