import random as rnd
from collections.abc import Generator


def dice(sides: int, quantity: int = 1, modifier: float = 0) -> Generator[int | float, None, None]:
    """
    Dice rolling generator
    :param sides: Number of sides the dice has
    :param quantity: How many dice to roll
    :param modifier: What number to add (or subtract, with negative numbers) to each die roll
    """
    if (
            isinstance(sides, bool)
            or isinstance(quantity, bool)
            or isinstance(modifier, bool)
            or not isinstance(sides, int)
            or not isinstance(quantity, int)
            or not isinstance(modifier, (int, float))
    ):
        raise ValueError('Sides and quantity must be finite integers.')

    if sides < 2:
        raise ValueError('Sides must be at least 2.')

    if quantity < 1:
        raise ValueError('Quantity must be at least 1')

    for _ in range(quantity):
        yield rnd.randint(1, sides) + modifier
