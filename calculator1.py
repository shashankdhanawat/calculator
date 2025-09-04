def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiplication(x, y):
    return x * y

print("the operator")
print("1.add")
print("2.sub")
print("3.multiply")

choice = int(input('enter your choice (1/2/3): '))
num1 = float(input('enter first num: '))
num2 = float(input('enter second num: '))

if choice == 1:
    print(num1, "+", num2, "=", add(num1, num2))
elif choice == 2:
    print(num1, "-", num2, "=", subtract(num1, num2))
elif choice == 3:
    print(num1, "*", num2, "=", multiplication(num1, num2))
else:
    print("wrong choice")