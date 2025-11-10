for i in range(1,4):
    for j in range(1,4):
        print(i, "x", j, "=", i* j)

print("-------------------------------")
#

words = ["apple", "banana"]

vowels = "aeiou"

for word in words:

   count = 0

   for ch in word:

       if ch in vowels:

           count = count+1

   print(word, "has", count, "vowels")
print("-----------------------------")


#

nums = [12, 345, 6]

for n in nums:

   count = 0

   for ch in str(n):

       count =count+ 1

   print(n, "has", count, "digits")