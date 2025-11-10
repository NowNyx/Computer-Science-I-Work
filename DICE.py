import random


name1 = input("Player 1, pick a name: ")
name2 = input("Player 2, pick a name: ")

s1 = s2 = 0

for i in range(3):
    print(f"*******Round 1********")
    play1 = input(f"{name1} hit 1 to roll the dice")
    d1 = random.randint = (1,6)
    d2 = random.randint(1,6)
    s1 = s1 +d1 + d2
    print(f"{d1} {d2}")