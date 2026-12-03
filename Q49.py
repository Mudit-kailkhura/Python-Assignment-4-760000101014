# Q49. Write a program to create a user-defined module for student marks calculation and use it in another Python program.
import os
import sys
import tempfile

# creating marks_module.py automatically here and then importing it
folder = tempfile.mkdtemp()
module_code = """def total(marks):
    return sum(marks)

def average(marks):
    return sum(marks) / len(marks)

def percentage(marks, max_marks=100):
    return (sum(marks) / (len(marks) * max_marks)) * 100
"""
with open(os.path.join(folder, "marks_module.py"), "w") as f:
    f.write(module_code)
sys.path.insert(0, folder)

import marks_module  # pyright: ignore

marks = [78, 85, 69, 90, 74]
print("Marks:", marks)
print("Total:", marks_module.total(marks))
print("Average:", marks_module.average(marks))
print("Percentage:", marks_module.percentage(marks), "%")
