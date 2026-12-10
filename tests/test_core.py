import unittest

from calculator.core import CalculatorError, evaluate, format_result


class TestEvaluate(unittest.TestCase):
    def test_basic_operations(self):
        self.assertEqual(evaluate("1+2"), 3)
        self.assertEqual(evaluate("10-4"), 6)
        self.assertEqual(evaluate("3*5"), 15)
        self.assertEqual(evaluate("10/4"), 2.5)
        self.assertEqual(evaluate("10%3"), 1)
        self.assertEqual(evaluate("2**3"), 8)

    def test_operator_precedence(self):
        self.assertEqual(evaluate("2+3*4"), 14)
        self.assertEqual(evaluate("(2+3)*4"), 20)
        self.assertEqual(evaluate("10-8/2"), 6)

    def test_unary_operators(self):
        self.assertEqual(evaluate("-5+3"), -2)
        self.assertEqual(evaluate("3*-2"), -6)
        self.assertEqual(evaluate("-(2+3)"), -5)

    def test_decimals(self):
        self.assertAlmostEqual(evaluate("0.1+0.2"), 0.3)
        self.assertEqual(evaluate("1.5*2"), 3.0)

    def test_division_by_zero(self):
        with self.assertRaises(CalculatorError):
            evaluate("1/0")
        with self.assertRaises(CalculatorError):
            evaluate("5%0")

    def test_invalid_expressions(self):
        for expr in ("", "1+", "abc", "1..2", "()", "*3"):
            with self.assertRaises(CalculatorError, msg=expr):
                evaluate(expr)

    def test_rejects_unsafe_input(self):
        with self.assertRaises(CalculatorError):
            evaluate("__import__('os').system('ls')")
        with self.assertRaises(CalculatorError):
            evaluate("len('abc')")


class TestFormatResult(unittest.TestCase):
    def test_whole_numbers(self):
        self.assertEqual(format_result(4.0), "4")
        self.assertEqual(format_result(-7.0), "-7")

    def test_fractional(self):
        self.assertEqual(format_result(2.5), "2.5")


if __name__ == "__main__":
    unittest.main()
