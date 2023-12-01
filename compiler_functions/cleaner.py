from warnings import warn


def preprocess(code):
    raise_errors_and_warnings(code)
    code = get_imports() + code

    code = code.replace("|>", ">>")
    code = code.replace("<|", "<<")

    return code


def raise_errors_and_warnings(code):
    shifting_operators = ["<<", ">>"]
    shifting_error = "When bit shifting, use the 'lshift' and 'rshift' function instead of the '>>' and '<<' operators respectively"

    io_functions = ["print", "input"]
    io_warning = "When performing io-operations, use cout and cin instead of the 'print' and 'input' functions respectively"

    for operator in shifting_operators:
        if operator in code:
            raise ShiftError(shifting_error)

    for function in io_functions:
        if function in code:
            warn(AlternateIOWarning(io_warning))


def get_imports():
    return "from qbstd import *\r\n\n"


class ShiftError(Exception):
    def __init__(self, message):
        self.message = message


class AlternateIOWarning(SyntaxWarning):
    def __init__(self, message):
        self.message = message
