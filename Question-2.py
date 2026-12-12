# Functions in Python: Modulo Calculator
def result(a, b):
    mod = a % b
    print("Modulo:", mod)
    return mod

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
result(num1, num2)
