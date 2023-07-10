from compiler_functions.parser_elements import *

def better_signature(code: str) -> str:
    results = full_signature.scan_string(code)
    replacements = []

    for lexed, start, end in results:
        _slice = code[start:end]

        name_type = lexed[0][0]
        name_def = lexed[1][0]

        if name_type != name_def:
            raise Exception(f"Function name in type signature and definition do not match: {name_type} != {name_def}")
        
        params_type = lexed[0][1][:-1]
        return_type = lexed[0][1][-1]
        
        if len(lexed[1]) < 2:
            params_def = []

        else:
            params_def = lexed[1][1]
        
        if len(params_type) == 1 and params_type[0] == "None":
            params_type = []

        if len(params_type) != len(params_def):
            raise Exception(
                f"Number of parameters in type signature and definition do not match: {len(params_type)} != {len(params_def)}")
        
        params = zip(params_def, params_type)
        params = [f"{param[0]}: {param[1]}" for param in params]
        params = ', '.join(params)

        replacement = f"def {name_def}({params}) -> {return_type}:\n"
        replacements.append((_slice, replacement))

    for _slice, replacement in replacements:
        code = code.replace(_slice, replacement)

    return code