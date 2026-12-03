/**
 * Implement method which calculates result of math operations accepting strings
 * like "4+5-1*2+5/2" and returns the result as a float/double.
 *
 * Build: javac Solution.java
 * Run: java Solution
 */

// If package is used, run from the root folder that contains folder 'misc'
// package misc.math_expression;

public class Solution {

    private enum State {
        START,
        LVALUE,
        AS_OPERATOR,
        MD_OPERATOR,
        AS_RVALUE,
        AS_RVALUE_MD_OPERATOR
    }

    private record ParsedNumber(double value, int nextPos) {}

    public static double calculateMathExpression(String expression) {
        if (expression == null) {
            throw new IllegalArgumentException("Expression cannot be null");
        }

        // Remove whitespace from the expression
        expression = expression.replace(" ", "");
        if (expression.isEmpty()) {
            throw new IllegalArgumentException("Expression cannot be empty");
        }

        double lvalue = 0.0;
        double rvalue = 0.0;
        char operator = '\0';
        char mdOperator = '\0';

        State state = State.START;
        int pos = 0;

        while (pos < expression.length()) {
            char ch = expression.charAt(pos);

            switch (state) {
                case START: {
                    ParsedNumber parsed = extractNumber(expression, pos);
                    lvalue = parsed.value();
                    pos = parsed.nextPos();
                    state = State.LVALUE;
                    break;
                }
                case LVALUE: { // e.g., 2
                    if (ch == '+' || ch == '-') {
                        operator = ch;
                        pos++;
                        state = State.AS_OPERATOR;
                    } else if (ch == '*' || ch == '/') {
                        operator = ch;
                        pos++;
                        state = State.MD_OPERATOR;
                    } else {
                        throw new IllegalArgumentException(
                                "Expected an operator at position " + pos + " in expression: " + expression);
                    }
                    break;
                }
                case AS_OPERATOR: { // e.g., 2+
                    ParsedNumber parsed = extractNumber(expression, pos);
                    rvalue = parsed.value();
                    pos = parsed.nextPos();
                    state = State.AS_RVALUE;
                    break;
                }
                case MD_OPERATOR: { // e.g., 2*
                    ParsedNumber parsed = extractNumber(expression, pos);
                    rvalue = parsed.value();
                    pos = parsed.nextPos();
                    lvalue = (operator == '*') ? lvalue * rvalue : lvalue / rvalue;
                    state = State.LVALUE;
                    break;
                }
                case AS_RVALUE: { // e.g., 2+3
                    if (ch == '+' || ch == '-') {
                        lvalue = (operator == '+') ? lvalue + rvalue : lvalue - rvalue;
                        operator = ch;
                        pos++;
                        state = State.AS_OPERATOR;
                    } else if (ch == '*' || ch == '/') {
                        mdOperator = ch;
                        pos++;
                        state = State.AS_RVALUE_MD_OPERATOR;
                    } else {
                        throw new IllegalArgumentException(
                                "Expected an operator at position " + pos + " in expression: " + expression);
                    }
                    break;
                }
                case AS_RVALUE_MD_OPERATOR: { // e.g., 2+3*
                    ParsedNumber parsed = extractNumber(expression, pos);
                    double number = parsed.value();
                    pos = parsed.nextPos();
                    rvalue = (mdOperator == '*') ? rvalue * number : rvalue / number;
                    lvalue = (operator == '+') ? lvalue + rvalue : lvalue - rvalue;
                    state = State.LVALUE;
                    break;
                }
            }
        }

        return lvalue;
    }

    private static ParsedNumber extractNumber(String expression, int pos) {
        int start = pos;
        while (pos < expression.length()
                && (Character.isDigit(expression.charAt(pos)) || expression.charAt(pos) == '.')) {
            pos++;
        }

        if (start == pos) {
            throw new IllegalArgumentException(
                    "Expected a number at position " + pos + " in expression: " + expression);
        }

        String numStr = expression.substring(start, pos);
        try {
            return new ParsedNumber(Double.parseDouble(numStr), pos);
        } catch (NumberFormatException exc) {
            throw new IllegalArgumentException(
                    "Invalid number '" + numStr + "' in expression: " + expression, exc);
        }
    }

    public static void testDriver(String expression, double expectedResult) {
        double result = calculateMathExpression(expression);
        System.out.println("Result of '" + expression + "' is: " + result);
        if (Double.compare(result, expectedResult) != 0) {
            throw new AssertionError("Expected " + expectedResult + ", but got " + result);
        }
        System.out.println(
                "Test passed for expression '" + expression + "' with expected result " + expectedResult + ".");
    }

    public static void main(String[] args) {
        testDriver("4+5-1*2+5/2", 9.5);
        testDriver("10-3.5*2", 3.0);
    }
}
