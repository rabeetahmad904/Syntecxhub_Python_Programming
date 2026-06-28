from src.utils import print_header, get_choice

# --- Core Math Engine (Isolated & Testable) ---

def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float:
    """Performs division and raises ZeroDivisionError defensively."""
    if b == 0:
        raise ZeroDivisionError("Application safety block: Cannot divide by zero.")
    return a / b

# --- Helper Input Handlers ---

def get_float_input(prompt: str) -> float:
    """Ensures user input is a valid floating-point number, preventing crashes."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("[-] Invalid number. Please enter a valid numerical value.")

# --- Runtime Module Interface ---

def run():
    current_result = None
    
    while True:
        print_header("PROJECT 1: RECURSIVE CALCULATOR")
        
        # Display current memory buffer status
        if current_result is not None:
            print(f" [Active Memory Buffer: {current_result}]")
            print("-" * 50)
            print("1. Continue calculation with current buffer")
            print("2. Clear memory buffer and start fresh")
            print("3. Return to Master Dashboard")
            print("-" * 50)
            
            calc_choice = get_choice("Select an operation option (1-3): ", ["1", "2", "3"])
            if calc_choice == "2":
                current_result = None
                continue
            elif calc_choice == "3":
                break  # Breaks the loop to route back to main.py cleanly
        
        # Get operands based on buffer state
        if current_result is None:
            num1 = get_float_input("Enter the first number: ")
        else:
            num1 = current_result
            
        print("\nSupported Operators: [ + ] [ - ] [ * ] [ / ]")
        operator = get_choice("Select operator: ", ["+", "-", "*", "/"])
        num2 = get_float_input("Enter the second number: ")
        
        # Execute math logic based on matching operator mapping
        try:
            if operator == "+":
                current_result = add(num1, num2)
            elif operator == "-":
                current_result = subtract(num1, num2)
            elif operator == "*":
                current_result = multiply(num1, num2)
            elif operator == "/":
                current_result = divide(num1, num2)
                
            print("-" * 50)
            print(f"[SUCCESS] Result: {num1} {operator} {num2} = {current_result}")
            print("-" * 50)
            
        except ZeroDivisionError as e:
            print(f"\n[-] Math Error: {e}")
            current_result = None  # Reset buffer safely on error execution
            
        input("\nPress Enter to continue...")