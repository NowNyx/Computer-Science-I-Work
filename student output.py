


sdata = "student_data.txt"

def write_names(first, last, filename):
    io = open(filename, "a")
    io.write(first.upper() + " " + last.upper() + "\n")
    io.close()

def write_address(address, filename):
    io = open(filename, "a")
    io.write(address.upper() + " "  + "\n")
    io.close()

def write_phone(phone, filename):
    with open(filename, "a") as fo:
        io = open(filename, "a")
        io.write(phone + " " + "\n")
        io.write("----------------------------\n")
        print("")

    
##################################################################
while True:
    fname = input ("Enter the students first name: ")
    lname = input ("Enter the students last name: ")
    state = input ("Enter the students address (TX, AR, SD etc;): ")
    phone = input("Enter the students phone number (XXX) XXX-XXXX: ")

    ##################################################################

    write_names(fname,lname, sdata)
    write_address(state, sdata)
    write_phone(phone, sdata)

    c = input("Input another student? Y/N: ")
    if c!= "Y":
        break