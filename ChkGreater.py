#Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.

def ChkGreater():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    if a > b:
        print(a, "is greater")
    else:
        print(b, "is greater")

ChkGreater()