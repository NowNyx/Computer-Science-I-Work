print("Writing to file")
fileout = open("outData11.txt", "w")
s0 = "A is a good programming language to learn in this AI era.."
fileout.write(s0 +"\n")
s1 = "HELP ME HELP ME IM DROWNING AHAASDFHNSUDFJIOESDGNVJISDFNIJGBFNDBNFDIJN"
fileout.write(s1 + "\n")
fileout.close()


##########################

student_data = open("students.txt", "a")

while True:
    name = input("pLEASE ENTER THE STUDENT NAME, ")
    major = input("pLEASE ENTER THE STUDENT MAJOR, ")
    state = input("pLEASE ENTER THE STUDENTS RESIDENCE STATE, ")

    student_data.write(name + "," + major + state + "," + "\n")

    ans = input("aDD MORE STUDENTS? Y/N, ")
    if ans.lower()!= "y":
        break

student_data.close()