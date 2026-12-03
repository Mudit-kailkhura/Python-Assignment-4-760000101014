# Q41. Write a Python program to create a user-defined module containing a function to calculate the square of a number and import it into another program.
import os
import sys
import tempfile


folder = tempfile.mkdtemp()
module_code = """def square(n):
    return n * n
"""
with open(os.path.join(folder, "square_module.py"), "w") as f:
    f.write(module_code)
sys.path.insert(0, folder)
import square_module  # type: ignore

print("Square of 7:", square_module.square(7))
