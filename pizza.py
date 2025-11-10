tax_rate = 0.08
topcost = 1.5
def bcc(size="s", toppings = 0):
    price = 0

    if size =="L":
        price = 15
    elif size == "M":
        price = 12
    elif size == "S":
        price = 9
    else:
        print("Invalid option")
        price = 0

    tc = topcost * toppings
    return price + tc
def calculate_tax(subtotal = 0):
    tax = tax_rate * subtotal
    return tax
def generate_bill():
    sze = input("Please enter a size [S, M, L] (Case Sensitive): ")
    top = int(input("Please enter the number of toppings: "))

    subtotal = bcc (size = sze, toppings = top)
    tax = calculate_tax(subtotal = subtotal)

    final_total = subtotal + tax
    print("Summary of your order:")
    print("----------------------")
    print(f"Pizza size is {sze}")
    print(f"Number of toppings are {top}")
    print(f"Subtotal is {subtotal}")
    print(f"The total price is: {final_total}")
    print("----------------------")
print("---------------------------------Welcome to the Pizza ordering application---------------------------------")
while True:
    generate_bill()

    orderagain = input("Would you like to place another order? y/n: ")
    if orderagain != "y":
        print("Thank you!")
        print("Visit us again!")
        break