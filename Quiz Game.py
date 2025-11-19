# Variables
import math
import random
score = 0
attempts = 0
correct = 0
incorrect = 0
high_score = 0
name = input("Please enter your name to begin the program. ")
print(f"Welcome, {name}!")
print("Enter a value between 1 and 3 to choose an option")
print("1. Start the game!")
print("2. View High Scores")
print("3. Exit")

# Menu Code
while True:
    try:
        option = int (input("Menu Choice: "))
        if option == 1:
            break
        elif option == 2:
            print(f"The High Score so far is {high_score}")
        elif option == 3:
            exit()
        else:
            print("Please enter a number between 1 and 3.")
    except ValueError:
        print("Please enter a number.")
# Game Code
input("Press any key to begin!")
with open ("questions.txt", "r") as f:
    question = f.readline()