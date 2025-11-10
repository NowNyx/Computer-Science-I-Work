import sys
attempt = 0
password = 'python123'

while attempt < 3:
    user = input (str ("Enter the password: "))
    if user != password:
        attempt +=1
        print (f'Number of invalid attempts {attempt}')
        if attempt == 3:
            sys.exit()
    if user == password:
        print (f'Number of invalid attempts {attempt}')
        sys.exit()