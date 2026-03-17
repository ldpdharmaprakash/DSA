#Even Number Program

def is_even(num):
    return num % 2 == 0

num = int(input("Enter a number: "))
if is_even(num):
    print("The number is even.")
else:
    print("The number is odd.")
