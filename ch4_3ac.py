nitems = int(input("Enter the number of items you plan on shopping for. "))
total = 0
items_list = ""

for i in range(nitems):
    it = input(f"Enter item{i+ 1}: ")
    budget = float(input("Enter the budget for your item: "))

    total = total + budget + it + ""
    print(f"You will buy {items_list}")
    print(f"The total budget is {total}")