import random
ans = "y"
answer = random.randint(1,15)
while ans == "y":
    guess = int(input("Guess a number between 1 and 15! "))
    if answer == guess:
        print(f'The answer was {answer}, you win!')
        break
    else:
        print("You did not pick the right number.")
        ans = input("Try again? y/n: ").lower()
        if ans !="y":
            print("Fuck you")
            break