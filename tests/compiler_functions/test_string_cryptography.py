import unittest

from qb.compiler_functions.string_cryptography import encrypt_strings, decrypt_strings


class TestStringCryptography(unittest.TestCase):
    def test_no_string(self):
        code = """
        print(1 + 2)
        """

        encrypted_code, encrypted_strings = encrypt_strings(code)

        self.assertEqual(decrypt_strings(encrypted_code, encrypted_strings), code)

    def test_single_string(self):
        code = """
        cout('Hello')
        """

        encrypted_code, encrypted_strings = encrypt_strings(code)

        self.assertEqual(decrypt_strings(encrypted_code, encrypted_strings), code)

    def test_two_strings(self):
        code = """
        cout('Hello')
        cin('Enter your age: ')
        """

        encrypted_code, encrypted_strings = encrypt_strings(code)

        self.assertEqual(decrypt_strings(encrypted_code, encrypted_strings), code)

    def test_single_fstring(self):
        code = """
        cout(f'Hello {}', 4)
        """

        encrypted_code, encrypted_strings = encrypt_strings(code)

        self.assertEqual(decrypt_strings(encrypted_code, encrypted_strings), code)

    def test_two_fstrings(self):
        code = """
        name = 'Theo'
        cout(f'Your name is {name}')

        age = 69
        cout(f'Your age is {}', age)
        """

        encrypted_code, encrypted_strings = encrypt_strings(code)

        self.assertEqual(decrypt_strings(encrypted_code, encrypted_strings), code)

if __name__ == '__main__':
    unittest.main()  # pragma: no cover
