import os
sal = int(input("Please enter your salary: "))
yow = int(input("Please enter how many years you have worked: "))
cscore = int(input("Please enter your credit score: "))
salv = 30000
yowv = 2
cscorev = 550
if sal >= salv:
        if yow >= yowv:
                print("Years on job.")
                if cscore >= cscorev:
                      print("Credit score")
                      print("You qualify for the loan")
                else:
                      print("Please improve your credit score.")
                      print("You do not qualify.")
        else:
               print("You need more years worked!!")
else:
       print("Salary must be higher!!")