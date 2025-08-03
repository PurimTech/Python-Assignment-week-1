def get_tokens():
    """Prompt repeatedly and extract exactly two numbers and one operator."""
    ops = ['+', '-', '*', '/']
    numbers = []
    operator = None

    while len(numbers) < 2 or operator not in ops:
        entry = input("Enter either a number or an operator (+, -, *, /): ").strip()
        if entry in ops and operator is None:
            operator = entry
        else:
            try:
                val = float(entry)
                numbers.append(val)
            except ValueError:
                print("Invalid entry. Please input a number or operator.")
    return numbers[0], numbers[1], operator

def calculate(num1, num2, operator):
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        if num2 == 0:
            print("Error: Division by zero.")
            return None+
        return num1 / num2

def main():
    num1, num2, operator = get_tokens()
    result = calculate(num1, num2, operator)
    if result is not None:
        print(f"{num1} {operator} {num2} = {result}")

if __name__ == "__main__":
    main()
