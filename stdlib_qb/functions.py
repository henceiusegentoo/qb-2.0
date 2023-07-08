from typing import TypeVar, Callable

A = TypeVar('A')
B = TypeVar('B')


def head(xs: list[A]) -> A:
    """Returns the first element of a list, if it is not empty, otherwise raise an exception."""

    return xs[0]


def tail(xs: list[A]) -> list[A]:
    """Returns the list without the first element, if it is not empty, otherwise raise an exception."""

    return xs[1:]


def init(xs: list[A]) -> list[A]:
    """Returns the list without the last element, if it is not empty, otherwise raise an exception."""

    return xs[:-1]


def words(s: str) -> list[str]:
    """Splits a string into a list of words."""

    return s.split()


def null(xs: list[A]) -> bool:
    """Returns True if the list is empty, otherwise False."""

    return len(xs) == 0


def elem(x: A, xs: list[A]) -> bool:
    """Returns True if the element is in the list, otherwise False."""

    return x in xs


def reduce(f: Callable[[A, A], A], xs: list[A]) -> A:
    """Reduces a list to a single value, using a function."""

    match len(xs):
        case 0:
            raise Exception('Cannot reduce an empty list')

        case 1:
            return xs[0]

    return f(xs[0], reduce(f, xs[1:]))


def sum(xs: list[int] | list[float]) -> int | float:
    """Returns the sum of all the elements in the list."""

    return reduce(lambda x, y: x + y, xs)


def prod(xs: list[int] | list[float]) -> int | float:
    """Returns the product of all the elements in the list."""

    return reduce(lambda x, y: x * y, xs)


def take(n: int, xs: list[A]) -> list[A]:
    """Returns the first n elements of the list."""

    return xs[:n]


def drop(n: int, xs: list[A]) -> list[A]:
    """Returns the list without the first n elements."""

    return xs[n:]


def concat(xs: list[list[A]]) -> list[A]:
    """Flattens a list of lists into a single list."""

    return reduce(lambda x, y: x + y, xs)