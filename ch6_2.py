filein = open("locations.csv", "r", encoding='utf-8')

lines = filein.readlines()
print(lines)
filein.close()


#####################################################
filein = open("locations.csv", "r", encoding='utf-8')

while lines !=" ":
    line = filein.readline()
    print(line)
filein.close()

close = input()
####################################################

print("Writing to file")
fileout = open("outData11.txt", "w")
s0 = "Python is a good programming language to learn in this AI era.."
fileout.write(s0 +"\n")
s1 = "Python also has many applications in AI, Data Science and Cyber Security"
fileout.write(s1 + "\n")
fileout.close()