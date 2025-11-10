age = 0
while True:
    try:
        age = int(input("Please enter your age: "))
        print(f"Your age is {age}.")
    except ValueError as v:
        print("Please enter a number not text dumb fuck.")
    break

#
print("-----------------------------------------------------")
a = 9
b = "five"
try:
    print(f"{a/b}")
except ZeroDivisionError as z:
    print(str(z))
    print("Please do not divide by Zero")
except Exception as e:
    print(str(e))
    print("Only use numbers for this process")
##################################################
try:
    fo = open("dataFile.txt", "r")
    data = fo.read()
    print(data)
except FileNotFoundError as fe:
    print(str(fe))
except Exception as E:
    print("Err")
finally:
    print("You are johned your egbert")