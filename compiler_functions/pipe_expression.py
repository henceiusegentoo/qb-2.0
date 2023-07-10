from compiler_functions.parser_elements import *

def pipe_expressions(code: str) -> str:
    result = pipe_expression.scan_string(code)
    replacements = []

    for lexed, start, end in result:
        _slice = code[start:end]

        replacement = lexed.as_list()

        pipe_i = 0
        while pipe_i < len(replacement):
            pipe_v = replacement[pipe_i]

            if pipe_i == 0:
                pipe_i += 1
                continue

            if len(pipe_v) == 1:
                pipe_v = pipe_v + ["("] + replacement[pipe_i-1] + [")"]
                replacement[pipe_i] = pipe_v
                replacement.pop(pipe_i-1)
                pipe_i -= 1

            else:
                pipe_v[-2].append("".join(replacement[pipe_i-1]))
                pipe_v[-2] = ", ".join(pipe_v[-2])
                replacement[pipe_i] = pipe_v
                replacement.pop(pipe_i-1)
                pipe_i -= 1

            pipe_i += 1

        replacement = [item for sublist in replacement for item in sublist]
        replacement = "".join(replacement)
        
        replacements.append((_slice, replacement))

    for _slice, replacement in replacements:
        code = code.replace(_slice, replacement)

    return code