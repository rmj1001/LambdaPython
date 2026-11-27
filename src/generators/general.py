from collections.abc import Generator, Iterable, Iterator
from decimal import Decimal as Dec
from math import isfinite


def counter(start: int | float = 0, step: int | float = 1) -> Generator[int | float, None, None]:
    """
    Clean-room re-implementation of Python's 'count' function from itertools

    :param start: The beginning number
    :param step: How much to increment the counter with each iteration
    :return: Generator yielding integers or floats
    """
    if (
            isinstance(start, bool) or isinstance(step, bool)
            or not isinstance(start, (int, float)) or not isinstance(step, (int, float))
            or not isfinite(start) or not isfinite(step)
    ):
        raise ValueError("start and step must be finite numbers")

    current: Dec = Dec(str(start))
    inc: Dec = Dec(str(step))

    while True:
        val: int | float = int(current) if current == current.to_integral_value() else float(current)
        current += inc
        yield val


def cycle[T](items: Iterable[T], iterations: int = -1) -> Generator[T, None, None]:
    """
    Clean-room re-implementation of Python's 'cycle' function from itertools

    :param items: The iterable to cycle through
    :param iterations: Number of times to cycle through items (<0 goes on forever)
    """
    if (
            not isinstance(items, Iterable)
            or isinstance(iterations, bool)
            or not isinstance(iterations, int)
    ):
        raise ValueError("Items must be an iterable type, and iterations must be a finite integer.")

    if iterations == 0:
        return

    first_pass: bool = True
    cache: list[T] = []
    repeater: Iterator[int | float | None] = ranger(iterations) if iterations > 0 else repeat(None)

    for _ in repeater:
        if first_pass:
            for i in items:
                cache.append(i)
                yield i
            first_pass = False
        else:
            if not cache:
                return

            for i in cache:
                yield i


def ranger(
        start: int | float = 0,
        end: int | float | None = None,
        step: int | float = 1
) -> Iterator[int | float]:
    """
    Clean-room re-implementation of Python's 'range' function

    Notes:

    - If only one number is passed to the function (i.e. ranger(20)), then that number becomes the end number.
    - The end number is exclusive, so the function will go to the number just before the end. (i.e. ranger(20) -> 0-19)

    :param start: Beginning number
    :param end: Exclusive last number
    :param step: Increment amount
    """
    if (
            not isinstance(start, (int, float))
            or not isinstance(step, (int, float))
            or not isinstance(end, (int, float, None))
    ):
        raise ValueError("Start, end, and step must be finite numbers.")

    if step <= 0:
        raise ValueError("Steps must always be > 0.")

    current: Dec = Dec('0')
    stop: Dec = Dec('0')

    if end is None:
        current = Dec('0')
        stop = Dec(str(start))

    else:
        current = Dec(str(start))
        stop = Dec(str(end))

    increment = Dec(str(step))

    up: bool = stop > current

    while up and current < stop:
        value = current
        current += increment
        yield int(value) if value % 1 == 0 else float(value)

    while not up and current > stop:
        value = current
        current -= increment
        yield int(value) if value % 1 == 0 else float(value)


def repeat[T](value: T, iterations: int = -1) -> Iterator[T]:
    """
    Clean-room re-implementation of Python's 'repeat' function from itertools

    :param value: The value to repeat
    :param iterations: The number of times to repeat (<0 goes on forever)
    """
    if not isinstance(iterations, int):
        raise ValueError("Iterations must be a finite integer.")

    if iterations == 0:
        return

    if iterations < 0:
        while True:
            yield value

    for _ in ranger(iterations):
        yield value
