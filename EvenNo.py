# Write a program which accepts one number and prints all even numbers till that number.
def EvenNumbers():
    n = int(input("Enter a number: "))

    for i in range(1, n + 1):
        if i % 2 == 0:
            print(i, end=" ")

EvenNumbers()