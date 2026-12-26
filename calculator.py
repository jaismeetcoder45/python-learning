# my solution of calculator
a = int(input("Enter you first number"))
b = int(input("Enter you second number"))

op = input("Enter the operation you want to perform\n1. addition\n2. Subtraction\n3. Multiply\n 4.division\n")
if op=="1":
    print(a+b)
elif op=="2":
    print(a-b)
elif op=="3":
    print(a*b)
elif op=="4":
    print(a/b)
else:
    print("In.valid operation")