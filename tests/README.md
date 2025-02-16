# Tests

## Usage

### All test cases

```sh
poetry run pytest
```

### Single test case

```sh
python -m unittest tests/compiler_functions/test_string_cryptography.py
```

## ToDo

- [x] figure out how to run multiple tests
- [ ] use [doctests](https://docs.python.org/3/library/doctest.html)
- [x] can poetry be used for testing? (answer: yes)
- [ ] create code examples (does that belong here or rather in the top README?)
- [ ] try fuzz testing for e.g. [string cryptography](../qb/compiler_functions/string_cryptography.py)
