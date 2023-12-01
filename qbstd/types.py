collection = list | tuple

class Some[T]:
    def __init__(self, value: T):
        self.value = value

    def unwrap(self) -> T:
        return self.value

maybe = Some | None
either = Some | Exception 