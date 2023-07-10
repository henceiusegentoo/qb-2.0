from compiler_functions.parser_elements import *

def better_range(code: str) -> str:
    has_left = lambda x: x[0][0] != ".."
    has_right = lambda x: x[0][-1] != ".."

    only_has_left = lambda x: has_left(x) and not has_right(x)
    only_has_right = lambda x: has_right(x) and not has_left(x)
    has_both = lambda x: has_left(x) and has_right(x)

    results = list(range_syntax.scan_string(code))
    replacements = []

    both = filter(has_both, results)
    for lexed, start, end in both:
        _slice = code[start:end]
        
        replacement = f"range({lexed[0]}, {lexed[-1]})"
        replacements.append([_slice, replacement])

    right = filter(only_has_right, results)
    for lexed, start, end in right:
        _slice = code[start:end]

        replacement = f"range({lexed[-1]})"
        replacements.append([_slice, replacement])

    left = filter(only_has_left, results)
    for lexed, start, end in left:
        _slice = code[start:end]

        replacement = f"infinite_range({lexed[0]})"
        replacements.append([_slice, replacement])

    for _slice, replacement in replacements:
        code = code.replace(_slice, replacement)

    return code