from compiler_functions.parser_elements import *

def lambda_expressions(code: str) -> str:
    # Scan the code for lambda expressions
    results = list(lambda_expression.scan_string(code))

    # Filter out the results that have arguments
    has_args = filter(lambda x: len(x[0]) == 4, results)

    # Filter out the results that have no arguments
    no_args = filter(lambda x: len(x[0]) == 3, results)

    replacements = []
    
    # Replace lambda expressions with the correct syntax
    for lexed, start, end in has_args:
        _slice = code[start:end]

        replacement = lexed
        replacement[0] = "lambda"
        replacement[2] = f',{replacement[1]}'.join(replacement[2])
        replacement[3] = ":"
        replacement = ''.join(replacement)

        replacements.append((_slice, replacement))

    # Replace lambda expressions with the correct syntax
    for lexed, start, end in no_args:
        _slice = code[start:end]

        replacement = lexed
        replacement[0] = "lambda"
        replacement[2] = ":"
        replacement = ''.join(replacement)

        replacements.append((_slice, replacement))

    for _slice, replacement in replacements:
        code = code.replace(_slice, replacement)

    return code

def function_definitions(code: str) -> str:
    results = list(function_definition.scan_string(code))
    replacements = []

    for lexed, start, end in results:
        _slice = code[start:end]

        replacement = lexed
        replacement[0] = "def"
        replacement = ''.join(replacement)

        replacements.append((_slice, replacement))

    for _slice, replacement in replacements:
        code = code.replace(_slice, replacement)

    return code

def alternative_definitions(code: str) -> str:
    results = list(alternative_function_definition.scan_string(code))
    replacements = []

    for lexed, start, end in results:
        _slice = code[start:end].lstrip()

        if len(lexed) == 2:
            replacement = f"def {lexed[0]}({', '.join(lexed[1])}):\n"

        else:
            replacement = f"def {lexed[0]}():\n"

        replacements.append((_slice, replacement))

    for _slice, replacement in replacements:
        code = code.replace(_slice, replacement)

    return code

def up_one_syntax(code: str) -> str:
    results = list(up_one.scan_string(code))
    replacements = []

    for lexed, start, end in results:
        _slice = code[start:end]

        replacement = lexed
        replacement[1] = f"{replacement[0]} += 1"

        replacements.append((_slice, replacement[1]))

    for _slice, replacement in replacements:
        code = code.replace(_slice, replacement)

    return code

def down_one_syntax(code: str) -> str:
    results = list(down_one.scan_string(code))
    replacements = []

    for lexed, start, end in results:
        _slice = code[start:end]

        replacement = lexed
        replacement[1] = f"{replacement[0]} -= 1"

        replacements.append((_slice, replacement[1]))

    for _slice, replacement in replacements:
        code = code.replace(_slice, replacement)

    return code

def not_syntax(code: str) -> str:
    results = list(smaller_greater.scan_string(code))
    replacements = []

    for lexed, start, end in results:
        _slice = code[start:end]

        replacement = lexed
        replacement[0] = "!="
        replacement = ''.join(replacement)

        replacements.append((_slice, replacement))

    for _slice, replacement in replacements:
        code = code.replace(_slice, replacement)

    return code


def keyword_replacement(code: str) -> str:
    code = lambda_expressions(code)
    code = function_definitions(code)
    code = alternative_definitions(code)
    code = up_one_syntax(code)
    code = down_one_syntax(code)
    code = not_syntax(code)

    return code