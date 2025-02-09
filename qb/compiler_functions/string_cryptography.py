import re as regex
import time
import random
from multiprocessing.pool import ThreadPool


def __encrypt_fstring(fstring: str) -> dict:
    fstring_content = fstring[2:-1]
    parts = regex.split(r"{.*}", fstring_content)
    encrypted_parts = {}

    for part in parts:
        if part.strip() == "":
            continue

        part_id = f"part_{time.time_ns()}_{random.randint(0, 1000000)}"

        encrypted_parts[part_id] = part

    return encrypted_parts

def __encrypt_string(string: str) -> dict:
    string_content = string[1:-1]
    string_id = f"str_{time.time_ns()}_{random.randint(0, 1000000)}"

    return {string_id: string_content}


def encrypt_strings(code: str):
    """Encrypts strings in code"""

    # find all strings
    strings = regex.findall(r"(?<!f)[\"'].*[\"']", code)
    fstrings = regex.findall(r"f[\"'].*[\"']", code)

    encrypted = {}

    with ThreadPool() as pool:
        encrypted_fstrings = pool.map(__encrypt_fstring, fstrings)
        encrypted_strings = pool.map(__encrypt_string, strings)

    # flatten list of dicts
    encrypted_fstrings = {k: v for d in encrypted_fstrings for k, v in d.items()}
    encrypted_strings = {k: v for d in encrypted_strings for k, v in d.items()}

    encrypted.update(encrypted_fstrings)
    encrypted.update(encrypted_strings)

    print(encrypted)

    for id_, content in encrypted.items():
        code = code.replace(content, id_)

    return code, encrypted


def decrypt_strings(code: str, encrypted_strings: dict):
    """Decrypts strings in code"""

    for string_id, original_string in encrypted_strings.items():
        code = code.replace(string_id, original_string)

    return code
