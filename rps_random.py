import sys
import random
from enum import Enum 
class RPS(Enum):
    rock = 1
    paper = 2
    scissors = 3 

playerchioce = input("Enter 1,2,3: " )
    
try:
   player=RPS(int(playerchioce))
except ValueError:
    print("Invalid choice!")
    sys.exit()

computer = random.choice(list(RPS))

print("You chose:", player.name)
print("Computer chose:", computer.name)

if player == RPS.rock and computer == RPS.scissor:
    print("You win!")
elif player == RPS.paper and computer == RPS.rock:
    print("You win!")
elif player == RPS.scissors and computer == RPS.paper:
    print("You win!")
elif player == computer:
    print("Tie Game!")
else:
    print("Computer win!")

