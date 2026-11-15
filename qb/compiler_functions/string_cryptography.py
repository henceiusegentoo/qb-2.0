import re as regex

from hashlib import md5
from multiprocessing.pool import Pool


def __encrypt_string(string: str) -> list[tuple[str, str]]:
    string_id = "__string" + md5(string.encode()).hexdigest()

    return [(string_id, string)]


def encrypt_strings(code: str) -> tuple[str, list[tuple[str, str]]]:
    """Encrypts strings in code"""

    # find all strings
    strings = regex.findall(r"(?<!f)[\"'].*[\"']", code)
    fstrings = regex.findall(r"f[\"'].*[\"']", code)

    encrypted: list[tuple[str, str]] = []

    # An f-string is hidden as a whole, prefix included, like any other string. Hiding only the text
    # around its braces left `f<name>{...}<name>` behind, which the steps that parse the code as Python
    # (lists, pipes) cannot read. What stands inside the braces is therefore plain Python, not qb.
    with Pool() as pool:
        encrypted_fstrings = pool.map(__encrypt_string, fstrings)
        encrypted_strings = pool.map(__encrypt_string, strings)

    # flatten list of lists; f-strings first, so that a string inside one is not replaced on its own
    encrypted += [item for sublist in encrypted_fstrings for item in sublist]
    encrypted += [item for sublist in encrypted_strings for item in sublist]

    for id_, content in encrypted:
        code = code.replace(content, id_)

    return code, encrypted


def decrypt_strings(code: str, encrypted_strings: list[tuple[str, str]]) -> str:
    """Decrypts strings in code"""

    for string_id, original_string in encrypted_strings:
        code = code.replace(string_id, original_string)

    return code
