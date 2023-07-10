prefix = """from stdlib_qb.functions import *
from stdlib_qb.types import *
from stdlib_qb.wrappers import *

"""

def add_prefix(code: str) -> str:
    code = prefix + code
    return code