print("===== CALCULATOR =====")

num1 = float(input("Enter first number: "))
operator = input("Enter operator: ").lower()
num2 = float(input("Enter second number: "))

if operator in ["+", "add"]:
    result = num1 + num2

elif operator in ["-", "subtract"]:
    result = num1 - num2

elif operator in ["*", "multiply", "multiplication"]:
    result = num1 * num2

elif operator in ["/", "divide"]:
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Cannot divide by zero!"

else:
    result = "Invalid operator!"

print("Result:", result)