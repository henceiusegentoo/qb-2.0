import re as regex


def replace_keywords(code):
    definition_regex = r"\b(fn)\s+(\w+\s+\()\b"
    lambda_regex = r"fn\s*([^->]*)->"
    up_one_regex = r"(\w+)\s?\+\+"
    down_one_regex = r"(\w+)\s?\-\-"
    not_equal_regex = r"<>"

    code = regex.sub(definition_regex, r"def \2", code)
    code = regex.sub(lambda_regex, r"lambda \1:", code)
    code = regex.sub(up_one_regex, r"\1 += 1", code)
    code = regex.sub(down_one_regex, r"\1 -= 1", code)
    code = regex.sub(not_equal_regex, r"!=", code)

    return code


def better_range(code):
    range_function_regex_two_groups = regex.compile(r"(\w+)\.\.(\w+)")
    range_function_regex_one_group = regex.compile(r"\.\.(\w+)")
    range_function_regex_infinite = regex.compile(r"(\w+)\.\.")

    if ".." not in code:
        return code

    for b in regex.findall(range_function_regex_two_groups, code):
        code = code.replace(f"{b[0]}..{b[1]}", f"range({b[0]}, {b[1]})")

    for b in regex.findall(range_function_regex_one_group, code):
        code = code.replace(f"..{b}", f"range({b})")

    for b in regex.findall(range_function_regex_infinite, code):
        code = code.replace(f"{b}..", f"infinite_range({b})")

    return code