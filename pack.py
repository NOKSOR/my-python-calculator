history = []
last_result = None

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    return x / y

def floor_divide(x, y):
    return x // y

def mod(x, y):
    return x % y

while True:
   
    if last_result is not None:
        use_last = input(f"Use previous result ({last_result})? (y/n): ").strip().lower()
        if use_last == 'y':
            a = last_result
        else:
            a = float(input("Enter first number: ").replace(",", "."))
    else:
        a = float(input("Enter first number: ").replace(",", "."))

    
    b = float(input("Enter second number: ").replace(",", ".")) 
    operation = input("Enter action (+, -, *, /, //, %): ").strip()

    if operation == "+":
        result = add(a, b)
    elif operation == "-":
        result = subtract(a, b)
    elif operation == "*":
        result = multiply(a, b)
    elif operation == "/":
        if b == 0:
            result = "You cant do that! (Division by zero)"
        else:
            result = divide(a, b)
    elif operation == "//":
        if b == 0:
            result = "Error: womp-womp! (Division by zero)"
        else:
            result = floor_divide(a, b)
    elif operation == "%":
        if b == 0:
            result = "Error: can't get remainder of zero!"
        else:
            result = mod(a, b)
    else:
        result = "Error: you're not the smart one, huh?"

    print(f"Результат: {result}")

    if isinstance(result, (int, float)):
        last_result = result
        history.append(result)

    stop = input("Enter 'stop' to exit, or Enter to continue: ").strip().lower()
    if stop == "stop":
        break

print("\nHistory of calculations:", history)
print("See you later!")
