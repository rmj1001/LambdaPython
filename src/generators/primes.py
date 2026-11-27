import math
from collections.abc import Generator


def primes(end: int) -> Generator[int, None, None]:
    """
    Prime number generator using the sieve of eratosthenes
    :param end: The end of the range to find prime numbers in
    """
    if not isinstance(end, int):
        raise TypeError("end must be a finite integer.")

    if end < 2:
        return

    mid: int = math.isqrt(end)
    sieved: list[bool] = [False] * (end + 1)

    for i in range(2, end + 1):
        if not sieved[i]:
            if i <= mid:
                for x in range(i * i, end + 1, i):
                    sieved[x] = True

            yield i
