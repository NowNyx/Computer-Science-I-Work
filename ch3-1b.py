'''
A salesman enters his amount of sales for this month
He gets a thank you message and a bonus of 10% if the sales amount is $2000 or greater
If he does not meet $2000, he gets a thank you message and no bonus.

Plan
1. Display sales message
2. Request user sales amount for the month
3. Store the amount which must be an integer in a variable
4. Check the sales amount against the threshold of 2000
5. If the sales amount is greater than $2000, provide a 10% bonus and a message stating so
6. Display bonus infomation
7. If he did not meet $2000, display the closing message with no bonus mentioned
'''
'''
sales_threshhold = 2000
print("------------------------------------------------------")
print("---------Welcome to the Sales Reporting Tool.---------")
print("------------------------------------------------------")
print(f"This months sales threshold is:", sales_threshhold)
sales = int (input("Please enter your sales amount for the month: "))


bonus_percent = 0.1

if sales >= sales_threshhold:
    print(f"Thank you.")
    print (f"Congratulations, your bonus is: {sales*bonus_percent}")
if sales<= sales_threshhold:
    print(f"Thank you.")
    print (f"Unfortunately you did not meet your sales threshold, you will not be recieving a bonus.")
    print (f"Sales threshold is: ", sales_threshhold)
'''

print("------------------------------------------------------")
print("---------Welcome to the Grade Reporting Tool.---------")
print("------------------------------------------------------")

grade = int (input("Please enter your current grade: "))
pass_grade = 60

if grade >=60:
    print("Congratulations, you passed!")
else:
    print("You did not pass this course.")
    print("Passing grade is 60.")
