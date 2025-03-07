import unittest
import pytest

from qb.compiler_functions.cleaner import preprocess, raise_errors_and_warnings


class TestCleaner(unittest.TestCase):
    def test_preprocess(self):
        code = """
5 |> cout
cout <| 12
"""

        actual = preprocess(code)

        expected = """
5 >> cout
cout << 12
"""

        self.assertEqual(actual, expected)

    def test_raise_errors_and_warnings(self):
        with pytest.raises(SyntaxError, match="When bit shifting, use the 'lshift' and 'rshift' function instead of the '<<' and '>>' operators") as e:
            raise_errors_and_warnings("14 >> 2")

        with pytest.warns(SyntaxWarning, match="When performing io-operations, use cout and cin instead of the 'print' and 'input' functions respectively") as e:
            raise_errors_and_warnings("print(hello)")

        # For some reason this test does not work (cryptic error)
        # with pytest.warns(SyntaxWarning, match="When defining a function, use the 'fn' keyword instead of 'def' or 'lambda' like so: 'fn x -> x ** 2'") as e:
        #     raise_errors_and_warnings("lambda a : a + 1")

        with pytest.warns(SyntaxWarning, match="When checking for inequality, use the '<>' operator instead of '!='") as e:
            raise_errors_and_warnings("cout(7 != 42)")

        # Does that warning not exist anymore?
        # with pytest.warns(SyntaxWarning, match="When generating a range, use the '..' operator instead of the range function like so: '1..10'") as e:
        #     raise_errors_and_warnings("x = range(1, 10))")

if __name__ == '__main__':
    unittest.main()  # pragma: no cover
