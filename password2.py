password = "deltaruined"
limit = 3
user = input ("Please enter your username: ")
for i in range(limit):
    up = input("Please enter your password: ")
    if up == password:
        print("Hello {user}!")
    else:
        print("Wrong Password.")