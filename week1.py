# Exercise 1: largest of two numbers (with equal case)
a = float(input("Enter the first number (A): "))   # read A as a number (accepts decimals)
b = float(input("Enter the second number (B): "))  # read B as a number

# Compare the two numbers and print which is largest or if they are equal
if a > b:
    print("The largest number is", a)
elif b > a:
    print("The largest number is", b)
else:
    print("Both numbers are equal:", a)