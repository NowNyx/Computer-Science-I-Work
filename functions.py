def calc_tax(income = 7000, tax = 0.2):
    return income * tax

t1 = calc_tax()
print(t1)

salary = int(input("Please enter your income: "))
t2 = calc_tax(income=salary)
print(t2)

ntax = float (input("Please enter the tax percentage [0.0 - 1.0]: "))
t3 = calc_tax(tax = ntax)
print(t3)

salary = int(input("Please enter your income: "))
ntaxt = float(input("Please enter your tax percentage [0.0 - 0.1:]: "))
t4 = calc_tax(income=salary, tax=ntax)
print(t1, t2 ,t3, end = "+", sep=": :")