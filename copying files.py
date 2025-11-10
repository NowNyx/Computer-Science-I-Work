print("Start")
###///Vars\\\###
source_file = "pg64317.txt"
destination_file = "pg64317.txt.copy"
###///Open and write\\\###
with open(source_file, 'r', encoding= "utf-8") as sfo , open(destination_file, "w") as dfo:
    data = sfo.read()
    dfo.write(data)
print("End")