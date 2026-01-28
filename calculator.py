expression = input("Enter a calculation: ")
if "+" in expression:
    a, b = expression.split("+")
    result = float(a) + float(b)
    print("Result:", result)

elif "-" in expression:
    a, b = expression.split("-")
    result = float(a) - float(b)
    print("Result:", result)

else:
    print("Only addition(+) and subtraction (-) are supported.")