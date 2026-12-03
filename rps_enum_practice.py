import random
from enum import Enum

class RPS(Enum):
    Rock = 1
    Paper = 2
    Scissors = 3

computer = random.choice(list(RPS))

print(computer)
print(computer.name)
print(computer.value)