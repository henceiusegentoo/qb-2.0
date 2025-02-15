import unittest

from qb.compiler_functions.multi_line_lambda import multi_line_lambda

class TestMultiLineLambda(unittest.TestCase):
    def test_single_line_lambda(self):
        code = """
fn x -> {|
x + 1
|}
"""

        actual = multi_line_lambda(code)

        expected = """
def lambda_1739649673123982474_233368(x ):
x + 1
fn x -> lambda_1739649673123982474_233368(x )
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

        expected = """
def lambda_1739649941719602401_788556(x ):
x + 1
x + 2
fn x -> lambda_1739649941719602401_788556(x )
"""

        self.assertEqual(actual, expected)

if __name__ == '__main__':
    unittest.main()  # pragma: no cover
