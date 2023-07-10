import sys
import os
import shutil
import termcolor
from compiler_functions.keyword_replacement import keyword_replacement
from compiler_functions.better_range import better_range
from compiler_functions.better_functions import better_signature
from compiler_functions.pipe_expression import pipe_expressions
from compiler_functions.entry_point_management import manage_entry_point
from compiler_functions.prefix_management import add_prefix

def main(args) -> None:
    main_file = "main.qb"
    files = []
    run = False
    help_message = f"""╭─────────────────────────────────────────────────────────────╮
│ Usage: {termcolor.colored('qb', 'blue')} [{termcolor.colored('options', 'green')}] [{termcolor.colored('files', 'green')}]                                 │
├─────────────────────────────────────────────────────────────┤
│ Options:                                                    │
│   -h: Show this message                                     │
│   -r: Run the main file                                     │
│   -m: Specify the main file (default: main.qb)              │
╰─────────────────────────────────────────────────────────────╯"""

    for arg in args:
        match arg:
            case "-h":
                print(help_message)

            case "-r":
                run = True

            case "-m":
                main_file = args[args.index(arg) + 1]

            case _:
                files.append(arg)

    if not files:
        files = [file for file in os.listdir() if file.endswith(".qb")]
    
    if not files:
        exit("No files .qb found")

    for file in files:
        code = read(file)
        code = compile_chain(code)
        write(file[:-3] + ".py", code)

    file_location = __file__.replace("main.py", "")
    stdlib_location = os.path.join(file_location, "stdlib_qb")
    shutil.copytree(stdlib_location, "stdlib_qb", dirs_exist_ok=True)

    if run:
        os.system(f"python {main_file[:-3]}.py")

def read(file_name: str) -> str:
    with open(file_name, "r") as file:
        return file.read()
    
def write(file_name: str, code: str) -> None:
    with open(file_name, "w") as file:
        file.write(code)

def compile_chain(code: str) -> str:
    code = better_signature(code)
    code = keyword_replacement(code)
    code = better_range(code)
    code = pipe_expressions(code)
    code = manage_entry_point(code)
    code = add_prefix(code)

    return code

if __name__ == "__main__":
    main(sys.argv[1:])