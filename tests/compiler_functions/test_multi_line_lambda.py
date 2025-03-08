import re as regex
import unittest

from qb.compiler_functions.multi_line_lambda import multi_line_lambda

def remove_random_id_from_lambda(code: str) -> str:
    return regex.sub('lambda_[0-9]+_[0-9]+', 'lambda', code)

class TestMultiLineLambda(unittest.TestCase):
    def test_single_line_lambda(self):
        code = """
fn x -> {|
x + 1
|}
"""

        actual = multi_line_lambda(code)
        actual = remove_random_id_from_lambda(actual)

        expected = """
def lambda(x ):
x + 1
fn x -> lambda(x )
"""

        self.assertEqual(actual, expected)

    def test_two_line_lambda(self):
        code = """
fn x -> {|
x + 1
x + 2
|}
"""

        actual = multi_line_lambda(code)
        actual = remove_random_id_from_lambda(actual)

        expected = """
def lambda_1739649941719602401_788556(x ):
x + 1
x + 2
fn x -> lambda_1739649941719602401_788556(x )
"""

        expected = remove_random_id_from_lambda(expected)

        self.assertEqual(actual, expected)

if __name__ == '__main__':
    unittest.main()  # pragma: no cover
