import random

def roll_die(sides):
    """Returns a random whole number from 1 through the number of sides."""
    return random.randint(1, sides)
