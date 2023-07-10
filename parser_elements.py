import pyparsing as pp

name = pp.Word(pp.alphas, pp.alphanums + "_")
number = pp.Word(pp.nums) | pp.Word(pp.nums + ".")
string = pp.QuotedString('"', escChar='\\', unquote_results=False) | pp.QuotedString(
    "'", escChar='\\', unquote_results=False)
comma = pp.Literal(",")
arrow_right = pp.Keyword("->")
double_plus = pp.Literal("++")
double_minus = pp.Literal("--")
smaller_greater = pp.Literal("<>")
whitespace = pp.White()
double_dot = pp.Literal("..")
double_colon = pp.Literal("::")
colon = pp.Literal(":")
open_parenthesis = pp.Literal("(")
close_parenthesis = pp.Literal(")")
equal_sign = pp.Literal("=")
pipe_operator = pp.Literal("|>")
open_bracket = pp.Literal("[")
close_bracket = pp.Literal("]")
eol = pp.line_end.suppress()
line_start = pp.line_start.suppress()

function_keyword = pp.Keyword("fn") | pp.Keyword("def")

_list = (
    open_bracket
    + pp.SkipTo(close_bracket, include=True)
)

encapsulated = (
    open_parenthesis
    + pp.SkipTo(close_parenthesis, include=True)
)

lambda_expression = (
    function_keyword
    + whitespace
    + pp.Optional(pp.Group(pp.delimited_list(name, delim=comma)))
    + arrow_right
)

function_definition = (
    function_keyword
    + whitespace
    + name
)

full_function_definition = (
    function_keyword.suppress()
    + whitespace.suppress()
    + name
    + open_parenthesis.suppress()
    + pp.Group(pp.Optional(pp.delimited_list(name, delim=comma)))
    + close_parenthesis.suppress()
    + colon.suppress()
    + eol
)

up_one = (
    name
    + double_plus
)

down_one = (
    name
    + double_minus
)

range_syntax = (
    (name | number) + double_dot + (name | number) |
    double_dot + (name | number) |
    (name | number) + double_dot
)

type_signature = (
    name
    + double_colon.suppress()
    + pp.Group(name
    + arrow_right.suppress()
    + name
    + pp.Optional(pp.OneOrMore(arrow_right.suppress() + name)))
)

alternative_function_definition = (
    line_start
    + name
    + pp.Optional(pp.Group(pp.delimitedList(name, delim=comma)))
    + equal_sign.suppress()
    + eol
)

full_signature = (
    pp.Group(type_signature)
    + pp.Group(full_function_definition | alternative_function_definition)
)

function_call = (
    (name | open_parenthesis + lambda_expression + close_parenthesis)
    + open_parenthesis
    + pp.Group(pp.SkipTo(close_parenthesis))
    + close_parenthesis
)

pipe_expression = (
    pp.Group((string | function_call | _list | encapsulated | number | name))
    + pp.OneOrMore(pipe_operator.suppress()
    + pp.Group((string | function_call | _list | encapsulated | number | name)))
)

entry_point = (
    pp.Keyword("@entry")
    + (eol | (open_parenthesis.suppress() + pp.SkipTo(close_parenthesis) + close_parenthesis.suppress()))
    + function_definition
)