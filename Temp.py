
temp = int (input(f"What's the current temperature? "))
if temp <40:
    print("Colddddd")
else: print("Hotttt")

cold = input("Is it cold outside? y/n: ")
rain = input("Is it raining outside? y/n: ")

if cold == "n" and rain == "y":
    print("You should bring an umbrella")

if cold == "y" and rain == "y":
    print("You should wear a jacket.")

if cold == "y" and rain == "n":
    print("You should wear a jacket still")

(input("Press any key to exit."))