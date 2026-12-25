# Write a program which accepts one number and prints multiplication table of that number.

def Table():
    n = int(input("Enter a number: "))

    for i in range(1, 11):
        print(n * i, end=" ")

Table()