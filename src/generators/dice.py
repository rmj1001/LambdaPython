import math
import random as rnd
from collections.abc import Generator

from src.utilities.valid_type import valid_type


def dice(sides: int, quantity: int = 1, modifier: int | float = 0) -> Generator[int | float, None, None]:
    """
    Dice rolling generator.

    :param sides: Number of sides the dice has
    :param quantity: How many dice to roll
    :param modifier: What number to add (or subtract, with negative numbers) to each die roll
    :raises TypeError: If an argument has an invalid type
    :raises ValueError: If modifier is NaN or infinite, sides < 2, quantity < 1
    """
    if not valid_type(sides, int, bool):
        raise TypeError('Sides must be an integer.')

    if not valid_type(quantity, int, bool):
        raise TypeError('Quantity must be an integer.')

    if not valid_type(modifier, (int, float), bool):
        raise TypeError('Modifier must be an integer or a float.')

    if isinstance(modifier, float) and not math.isfinite(modifier):
        raise ValueError('Modifier must be finite if it is a float.')

    if sides < 2:
        raise ValueError('Sides must be at least 2.')

    if quantity < 1:
        raise ValueError('Quantity must be at least 1.')

    def _gen() -> Generator[int | float, None, None]:
        for _ in range(quantity):
            yield rnd.randint(1, sides) + modifier

    return _gen()
