# Write a program which accepts one number and prints factorial of that number.

def Factorial():
    n = int(input("Enter a number: "))
    fact = 1

    for i in range(1, n + 1):
        fact = fact * i

    print(fact)

Factorial()