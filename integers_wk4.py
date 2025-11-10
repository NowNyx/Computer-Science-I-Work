# Ask the user to enter a number to check
# State a list that consists of the numbers 2, 3 and 7
# Set a win statement that is 0, if it is set to 1 the program ends
# Check the integer and if its divisible by 2, 3 or 7 end the program
# If the user types stop, the program will end, otherwise the program will continue running.


while True:
    divnums = [2, 3, 7]
    integer = int(input("Enter a number to check. "))
    win = 0
    for num in divnums: 
        if integer % num == 0:
            win = 1
        break
    if win:
        print("Correct!")
        exit()
    else:
        end = input("Incorrect, type stop to end, press enter to retry. ")
        if end == "stop":
            exit()