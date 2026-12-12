num1 = float(input("Enter first number: "))
operator = input("Enter an operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))
 
if operator == "+":
    print("Answer:", num1 + num2)
elif operator == "-":
    print("Answer:", num1 - num2)
elif operator == "*":
    print("Answer:", num1 * num2)
elif operator == "/":
    if num2 == 0:
        print("Error: Division by zero is not allowed.")
    else:
        print("Answer:", num1 / num2)
else:
    print("Error: Invalid operator.")
