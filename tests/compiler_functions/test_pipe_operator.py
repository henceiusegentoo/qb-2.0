import unittest
import pytest

from qb.compiler_functions.pipe_operator import manage_pipes

class TestPipeOperator(unittest.TestCase):
    def test_right_pipe_operator(self):
        code = """
"hello world" >> cout
"""

        actual = manage_pipes(code)

        expected = """
cout('hello world')
"""

        self.assertEqual(actual, expected)

    def test_invalid_right_pipe_operator(self):
        code = """
"hello world" >> 1
"""
        with pytest.raises(TypeError, match="The right operand of the '>>' operator must be a function"):
            manage_pipes(code)

    def test_left_pipe_operator(self):
        code = """
cout << "hello world"
"""

        actual = manage_pipes(code)

        expected = """
cout('hello world')
"""

        self.assertEqual(actual, expected)

    def test_invalid_left_pipe_operator(self):
        code = """
1 << cin
"""
        with pytest.raises(TypeError, match="The left operand of the '<<' operator must be a function"):
            manage_pipes(code)

if __name__ == '__main__':
    unittest.main()  # pragma: no cover
