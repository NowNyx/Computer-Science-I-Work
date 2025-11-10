import random
hide = random.randint(1,15)
ans = "y"

while ans == "y" or ans == "yes":
    starting_score = 100
    print("Welcome to the number guessing game")
    print("Be careful, you start with 100 points. Each chance reduces your score by 25%")
    for i in range(4):
        guess = int(input("Guess the number."))
        if hide == guess:
            print (f"You won! the number was {hide}")
            starting_score = starting_score - i*0.25*starting_score
            print(f"You needed {i+1} attempts, your score is {starting_score}")
            break
        else:
            print("That is not the right score")