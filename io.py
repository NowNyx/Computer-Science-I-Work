def display_items():

    try:
        fi = open("wishlist.txt", 'r')
        data = fi.read()
        fi.close
        if data == "":
            print ("File Empty")
        else:
            print(data)
    except FileNotFoundError:
        print("File not found.")
    except Exception as ex:
        print(str(ex))
        print("File could not be read.")

def count_items():
    try:
        fi = open("wishlist.txt", 'r')
        data = fi.read()
        fi.close
        print(f"You have {len(data)} items in the wish list.")
        if data == "":
            print ("File Empty")
        else:
            print(data)
    except FileNotFoundError:
        print("File not found.")
    except Exception as ex:
        print(str(ex))
        print("File could not be read.")

    

while True:

    print("1. Add an item to the wish list.")
    print("2 Display items in the wish list.")
    print("3. Count the items in the wish list.")
    print("4. Exit the application.")
    print("*"*50)


    try:
        op = input("Please pick what you wish to do 1, 2, 3, 4: ")
        op = int(op)
    except:
        print("Err")
        print("/"*50)
        continue

    if op == 1:
        item = input("Please enter the item: ")
    elif op == 2:
        print("Displaying items")
        print('display_items')
    elif op == 3:
        print("Counting items")
        print(count_items)
    elif op == 4:
        print("Exiting...")
    else:
        print("Enter an option between 1 and 4")
        continue
    break