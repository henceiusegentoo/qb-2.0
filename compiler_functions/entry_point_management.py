from compiler_functions.parser_elements import *

def manage_entry_point(code: str) -> str:
    results = list(entry_point.scan_string(code))
    replacements = []
    entry_string = ""

    for lexed, start, end in results:
        keyword = lexed[0]
        function_name = lexed[-1]
        args = lexed[1] if len(lexed) > 4 else None
        
        if args:
            _slice = f"{keyword}({args})\n"
            entry_string = f"\n\rif __name__ == \"__main__\":\n\t{function_name}({args})"

        else:
            _slice = f"{keyword}\n"
            entry_string = f"\n\rif __name__ == \"__main__\":\n\t{function_name}()"

        replacement = ""

        replacements.append((_slice, replacement))

    for _slice, replacement in replacements:
        code = code.replace(_slice, replacement)

    code = code + entry_string
    return code