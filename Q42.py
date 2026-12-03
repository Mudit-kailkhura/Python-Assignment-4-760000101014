# Q42. Write a program to create a module containing functions for addition, subtraction, multiplication and division.
import os
import sys
import tempfile

# creating calculator_module.py automatically here and then importing it
folder = tempfile.mkdtemp()
module_code = """def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Division by zero not possible"
    return a / b
"""
with open(os.path.join(folder, "calculator_module.py"), "w") as f:
    f.write(module_code)
sys.path.insert(0, folder)

import calculator_module  # pyright: ignore

print("Addition:", calculator_module.add(20, 5))
print("Subtraction:", calculator_module.subtract(20, 5))
print("Multiplication:", calculator_module.multiply(20, 5))
print("Division:", calculator_module.divide(20, 5))
