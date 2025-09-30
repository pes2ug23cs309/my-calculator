"""
Calculator Module - Basic arithmetic operations
Students will extend this with more functions
"""

def add(a, b):
    """Add two numbers together"""
    return a + b

def subtract(a, b):
    """Subtract b from a"""
    return a - b

def multiply(a1, b1):
    """Multiply two numbers with input validation and logging."""
    if not isinstance(a1, (int, float)) or not isinstance(b1, (int, float)):
        raise TypeError("Both arguments must be numbers")
    
    # print(f"Multiplying {a1} × {b1}")  
    result = a1 * b1
    print(f"Result: {result}")
    return result

def divide(a1, b1):
    """Divide a by b with enhanced error handling."""
    if not isinstance(a1, (int, float)) or not isinstance(b1, (int, float)):
        raise TypeError("Division requires numeric inputs")
    if b1 == 0:
        raise ValueError(f"Cannot divide {a1} by zero as division by zero is undefined")
    
    # print(f"Dividing {a1} ÷ {b1}")  
    result = a1 / b1
    print(f"Result: {result}")
    return result

# TODO: Students will add multiply, divide, power, sqrt functions
def power(a,b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be numbers")
    
    result = a**b
    print(f"Result: {result}")
    return result

def sqrt(a):
    if not isinstance(a, (int, float)):
        raise TypeError("Argument must be numbers")
    if a < 0:
        raise ValueError(f"Cannot calculate square root of negative number")
    
    result = a**0.5
    print(f"Result: {result}")
    return result


if __name__ == "__main__":
    print("🧮 Calculator Module")
    print(f"2 + 3 = {add(2, 3)}")
    print(f"5 - 2 = {subtract(5, 2)}")