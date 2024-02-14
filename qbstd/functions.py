from .types import *


def head(xs: list) -> list:
    return xs[0]


def tail(xs: list) -> list:
    return xs[1:]


def collection_from(iterable):
    return collection(*iterable)
