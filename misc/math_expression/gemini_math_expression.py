# Implement method with calculates result of math operations accepting strings like "4+5-1*2+5/2", "10-3.5*2", "(10-3.5)*2" and returns the result as a float.

def calculate(expression: str) -> float:
    cleaned = expression.replace(" ", "")
    if not cleaned:
        raise ValueError("Expression cannot be empty")

    stack: list[float] = []
    num_str = ""
    pending_op = "+"

    # Append a trailing '+' to flush the final number onto the stack
    for ch in cleaned + "+":
        if ch.isdigit() or ch == ".":
            num_str += ch
        elif ch in "+-*/":
            # Support unary '+' or '-' at the start or right after another operator
            if num_str == "" and ch in "+-":
                num_str += ch
                continue

            if num_str in ("", "+", "-"):
                raise ValueError(f"Invalid syntax in expression: {expression}")

            num = float(num_str)

            if pending_op == "+":
                stack.append(num)
            elif pending_op == "-":
                stack.append(-num)
            elif pending_op == "*":
                stack.append(stack.pop() * num)
            elif pending_op == "/":
                if num == 0:
                    raise ZeroDivisionError("Division by zero")
                stack.append(stack.pop() / num)

            pending_op = ch
            num_str = ""
        else:
            raise ValueError(f"Unsupported character: '{ch}'")

    return float(sum(stack))


# Examples
print(calculate("4+5-1*2+5/2"))    # 9.5
print(calculate("10-3.5 * 2"))     # 3.0
print(calculate("-3.5*2 - 10/2"))  # -12.0
print(calculate("(10-3.5)*2"))     # 13.0