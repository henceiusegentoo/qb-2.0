import unittest

from qb.compiler_functions.string_cryptography import encrypt_strings, decrypt_strings

class TestStringCryptography(unittest.TestCase):
    def test_no_string(self):
        input = """
        print(1 + 2)
        """

        code, encrypted_strings = encrypt_strings(input)

        self.assertEqual(decrypt_strings(code, encrypted_strings), input)

    def test_single_string(self):
        input = """
        cout('Hello')
        """

        code, encrypted_strings = encrypt_strings(input)

        self.assertEqual(decrypt_strings(code, encrypted_strings), input)

    def test_two_strings(self):
        input = """
        cout('Hello')
        cin('Enter your age: ')
        """
        
        code, encrypted_strings = encrypt_strings(input)

        self.assertEqual(decrypt_strings(code, encrypted_strings), input)

if __name__ == '__main__':
    unittest.main()
