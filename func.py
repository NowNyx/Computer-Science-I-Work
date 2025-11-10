def x(a, b, c):
    return a**b, a**c

n=int(input("Enter a number "))
result1, result2 = x(n, 2, 3)
print(result1, result2)