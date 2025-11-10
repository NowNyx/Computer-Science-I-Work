import random

while True:
    print("Enter your name.")
    name = input("")
    print("Enter your sales amount.")
    sale = input("")

    customer_id = random.randint(1000000,9999999)
    msg_temp = f'Hello {name} \n Your ID is: {customer_id} \n We are happy to offer you a sale of {sale}% \n Thank you!'

    print(f'Send the following message to the customer:\n', msg_temp)
    d = input("Press E to exit or C to continue. ")
    if d !="e":
        continue
    else:
        break
    