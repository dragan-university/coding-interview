# Implement method with calculates result of math operations accepting strings like "4+5-1*2+5/2", "10-3.5*2", "(10-3.5)*2" and returns the result as a float.

_VALID_CHARS = set("0123456789.+-*/()")


def raise_unexpected(expr: str, pos: int) -> None:
    """Raise a descriptive ValueError for an unexpected character or syntax error at `pos`."""
    if pos < len(expr) and expr[pos] not in _VALID_CHARS:
        raise ValueError(f"Unsupported character: '{expr[pos]}'")
    raise ValueError(f"Invalid syntax in expression: {expr}")


def parse_number(expr: str, pos: int) -> tuple[float, int]:
    """Parse an integer or floating-point number starting at `pos` and return `(value, next_pos)`."""
    start = pos
    while pos < len(expr) and (expr[pos].isdigit() or expr[pos] == "."):
        pos += 1

    if pos == start:
        raise_unexpected(expr, pos)

    num_str = expr[start:pos]
    try:
        return float(num_str), pos
    except ValueError as exc:
        raise ValueError(f"Invalid number '{num_str}' in expression: {expr}") from exc


def parse_factor(expr: str, pos: int) -> tuple[float, int]:
    """Parse a primary unit (unary +/-, parenthesized expr, or number) and return `(value, next_pos)`."""
    if pos < len(expr) and expr[pos] in ("+", "-"):
        sign = -1.0 if expr[pos] == "-" else 1.0
        value, pos = parse_factor(expr, pos + 1)
        return sign * value, pos

    if pos < len(expr) and expr[pos] == "(":
        value, pos = parse_expr(expr, pos + 1)
        if pos >= len(expr) or expr[pos] != ")":
            raise ValueError(f"Unmatched '(' in expression: {expr}")
        return value, pos + 1

    return parse_number(expr, pos)


def parse_term(expr: str, pos: int) -> tuple[float, int]:
    """Parse multiplication and division of factors starting at `pos` and return `(value, next_pos)`."""
    value, pos = parse_factor(expr, pos)
    while pos < len(expr) and expr[pos] in ("*", "/"):
        op = expr[pos]
        rhs, pos = parse_factor(expr, pos + 1)
        if op == "*":
            value *= rhs
        else:
            if rhs == 0:
                raise ZeroDivisionError("Division by zero")
            value /= rhs
    return value, pos


def parse_expr(expr: str, pos: int) -> tuple[float, int]:
    """Parse addition and subtraction of terms starting at `pos` and return `(value, next_pos)`."""
    value, pos = parse_term(expr, pos)
    while pos < len(expr) and expr[pos] in ("+", "-"):
        op = expr[pos]
        rhs, pos = parse_term(expr, pos + 1)
        value = value + rhs if op == "+" else value - rhs
    return value, pos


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

    result, pos = parse_expr(cleaned, 0)
    if pos != len(cleaned):
        raise_unexpected(cleaned, pos)

    return float(result)


# Examples
print(calculate("4+5-1*2+5/2"))    # 9.5
print(calculate("10-3.5 * 2"))     # 3.0
print(calculate("-3.5*2 - 10/2"))  # -12.0
print(calculate("(10-3.5)*2"))     # 13.0
print(calculate("(10-3.5)*2+(2.5+(-1.5))*((-3.5)*2)"))    # 6.0

# Negative examples (expected to raise and handle exceptions)
invalid_expressions = [
    "",              # empty expression -> ValueError
    "10 / 0",        # division by zero -> ZeroDivisionError
    "(10 - 3.5",     # unmatched '(' -> ValueError
    "10 - 3.5)",     # trailing ')' / invalid syntax -> ValueError
    "10 + * 2",      # invalid syntax -> ValueError
    "1.2.3 + 4",     # invalid number -> ValueError
    "2 + a",         # unsupported character -> ValueError
]

for expr in invalid_expressions:
    try:
        result = calculate(expr)
        print(f"{expr!r} -> {result} (unexpectedly succeeded)")
    except (ValueError, ZeroDivisionError) as exc:
        print(f"{expr!r} -> {type(exc).__name__}: {exc}")