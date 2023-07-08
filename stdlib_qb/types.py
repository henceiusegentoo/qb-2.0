from dataclasses import dataclass
import functools
from typing import TypeVar, Generic, Callable, Union

A = TypeVar('A')
B = TypeVar('B')


@dataclass(frozen=True)
class Maybe(Generic[A]):
    '''A type that represents a value that may or may not be present.'''

    value: Union[A, None]

    def map(self, f: Callable[[A], B]) -> 'Maybe[B]':
        '''Applies a function, that doesn't return a Maybe, to the value, if it is present.'''

        if self.value is None:
            return Maybe(None)
        return Maybe(f(self.value))

    def bind(self, f: Callable[[A], 'Maybe[B]']) -> 'Maybe[B]':
        '''Applies a function, that returns a Maybe, to the value, if it is present.'''

        if self.value is None:
            return Maybe(None)
        return f(self.value)

    def extract(self) -> A:
        '''Extracts the value, if it is present, otherwise raise an exception.'''
        if self.value is None:
            raise Exception('Nothing to extract')
        return self.value

    def __repr__(self):
        return f'Maybe({self.value})'

def with_maybe(f: Callable[[A], B]) -> Callable[[Maybe[A]], Maybe[B]]:
    '''A decorator that wraps a function that doesn't return a Maybe, into a function that returns a Maybe.'''

    @functools.wraps(f)
    def wrapper(*args, **kwargs):
        return Maybe(f(*args, **kwargs))

    return wrapper


@dataclass()
class infinite_range():
    """Returns an object that can be used similar to a normal range object, but with no end."""

    start: int = 0
    step: int = 1

    def __iter__(self):
        return self

    def __next__(self):
        self.start += self.step
        return self.start - self.step

    def __getitem__(self, key):
        if isinstance(key, slice):
            start = key.start if key.start else self.start
            stop = key.stop if key.stop else float('inf')
            step = key.step if key.step else self.step

            return [self.start + i * self.step for i in range(start, stop, step)]
        else:
            return self.start + key * self.step

    def __len__(self):
        return float('inf')

    def __repr__(self):
        return f'infinite_range(start={self.start}, step={self.step})'

    def __str__(self):
        return f'range({self.start}, inf)'

    def __contains__(self, item):
        return (item - self.start) % self.step == 0