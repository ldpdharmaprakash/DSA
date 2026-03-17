#Armstrong Number Program

def is_armstrong(num):
    return num == sum(int(digit) ** len(str(num)) for digit in str(num))

num = int(input("Enter a number: "))
if is_armstrong(num):
    print("The number is an Armstrong number.")
else:
    print("The number is not an Armstrong number.")

