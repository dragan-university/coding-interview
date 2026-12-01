# Implement method with calculates result of math operations accepting strings like "4+5-1*2+5/2", "10-3.5*2", "(10-3.5)*2" and returns the result as a float.

def calculate(expression: str) -> float:
    """Evaluate a basic arithmetic expression string and return the result as a float.

    Supports +, -, *, /, parentheses, unary +/-, and integer or decimal numbers
    using a recursive-descent parser for the grammar:
        expr   -> term (('+' | '-') term)*
        term   -> factor (('*' | '/') factor)*
        factor -> ('+' | '-') factor | '(' expr ')' | number
    """
    cleaned = expression.replace(" ", "")
    if not cleaned:
        raise ValueError("Expression cannot be empty")

    pos = 0
    n = len(cleaned)
    valid_chars = set("0123456789.+-*/()")

    def raise_unexpected() -> None:
        """Raise a descriptive ValueError for an unexpected character or token at `pos`."""
        if pos < n and cleaned[pos] not in valid_chars:
            raise ValueError(f"Unsupported character: '{cleaned[pos]}'")
        raise ValueError(f"Invalid syntax in expression: {expression}")

    def parse_expr() -> float:
        """Parse addition and subtraction of terms (lowest precedence)."""
        nonlocal pos
        value = parse_term()
        while pos < n and cleaned[pos] in ("+", "-"):
            op = cleaned[pos]
            pos += 1
            rhs = parse_term()
            value = value + rhs if op == "+" else value - rhs
        return value

    def parse_term() -> float:
        """Parse multiplication and division of factors (higher precedence than +/-)."""
        nonlocal pos
        value = parse_factor()
        while pos < n and cleaned[pos] in ("*", "/"):
            op = cleaned[pos]
            pos += 1
            rhs = parse_factor()
            if op == "*":
                value *= rhs
            else:
                if rhs == 0:
                    raise ZeroDivisionError("Division by zero")
                value /= rhs
        return value

    def parse_factor() -> float:
        """Parse a primary unit: unary +/-, a parenthesized expr, or a number literal."""
        nonlocal pos
        if pos < n and cleaned[pos] in ("+", "-"):
            sign = -1.0 if cleaned[pos] == "-" else 1.0
            pos += 1
            return sign * parse_factor()

        if pos < n and cleaned[pos] == "(":
            pos += 1
            value = parse_expr()
            if pos >= n or cleaned[pos] != ")":
                raise ValueError(f"Unmatched '(' in expression: {expression}")
            pos += 1
            return value

        start = pos
        while pos < n and (cleaned[pos].isdigit() or cleaned[pos] == "."):
            pos += 1

        if pos == start:
            raise_unexpected()

        num_str = cleaned[start:pos]
        try:
            return float(num_str)
        except ValueError as exc:
            raise ValueError(f"Invalid number '{num_str}' in expression: {expression}") from exc

    result = parse_expr()
    if pos != n:
        raise_unexpected()

    return float(result)


# Examples
print(calculate("4+5-1*2+5/2"))    # 9.5
print(calculate("10-3.5 * 2"))     # 3.0
print(calculate("-3.5*2 - 10/2"))  # -12.0
print(calculate("(10-3.5)*2"))     # 13.0