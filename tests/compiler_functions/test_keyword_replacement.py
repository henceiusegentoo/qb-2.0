import unittest
import pytest

from qb.compiler_functions.keyword_replacement import replace_keywords, better_range, entry_point


class TestKeywordReplacement(unittest.TestCase):
    def test_replace_keywords(self):
        code = """
fn test():
    i = 5
    if i < 10:
        i++
    else:
        i--
"""

        actual = replace_keywords(code)

        expected = """
def test():
    i = 5
    if i < 10:
        i += 1
    else:
        i -= 1
"""

        self.assertEqual(actual, expected)

    def test_better_range(self):
        code = """
        for i in 0..9:
            pass

        for i in ..9:
            pass

        for i in 0..:
            pass
        """

        actual = better_range(code)

        expected = """
        for i in range(0, 9):
            pass

        for i in range(9):
            pass

        for i in infinite_range(0):
            pass
        """

        self.assertEqual(actual, expected)

class TestEntryPoint(unittest.TestCase):
    def test_no_entry_point(self):
        code = """
cout(42)
"""

        actual = entry_point(code)

        expected = """
cout(42)
"""

        self.assertEqual(actual, expected)

    def test_entry_point(self):
        code = """
@entrypoint
fn main():
    "hello world" |> cout
"""

        actual = entry_point(code)

        expected = """
fn main():
    "hello world" |> cout

if __name__ == "qb.__main__":
\tmain()
"""

        self.assertEqual(actual, expected)

    def test_two_entry_points(self):
        code = """
@entrypoint
fn main():
    "hello world" |> cout

@entrypoint
fn start():
    "another entrypoint |> cout"
"""

        with pytest.raises(Exception) as e:
            entry_point(code)
            self.assertEqual(e, 'Multiple entry points found')

    def test_entry_point_without_function_signature(self):
        code = """
@entrypoint
"""

        with pytest.raises(Exception) as e:
            entry_point(code)
            self.assertEqual(e, 'No function signature found after entry point')


if __name__ == '__main__':
    unittest.main()
