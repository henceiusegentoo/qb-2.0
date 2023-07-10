from keyword_replacement import keyword_replacement
from better_range import better_range
from better_functions import better_signature
from pipe_expression import pipe_expressions
from entry_point_management import manage_entry_point

def main() -> None:
    file_name = "test"
    code = read(file_name + ".qb")

    code = compile_chain(code)

    write(file_name + ".py", code)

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

    return code

if __name__ == "__main__":
    main()