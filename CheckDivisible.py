#Write a program which accepts one number and checks whether it is divisible by 3 and 5

def CheckDivisible():
    n = int(input("Enter a number: "))

    if n % 3 == 0 and n % 5 == 0:
        print("Number is divisible by 3 and 5")
    else:
        print("Number is not divisible by 3 and 5")

CheckDivisible()