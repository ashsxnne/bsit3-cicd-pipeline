def add(a, b):
    return a - b # <--- Intentionally broken for the lab

def subtract(a, b):
    return a - b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b