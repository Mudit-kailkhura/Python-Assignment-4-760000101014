# Q50. Write a program to create a simple user-defined package containing two modules and import functions from both modules.
import os
import sys
import tempfile


folder = tempfile.mkdtemp()
pkg = os.path.join(folder, "mypackage")
os.mkdir(pkg)

with open(os.path.join(pkg, "__init__.py"), "w") as f:
    f.write("")

with open(os.path.join(pkg, "math_ops.py"), "w") as f:
    f.write("def add(a, b):\n    return a + b\n\ndef multiply(a, b):\n    return a * b\n")

with open(os.path.join(pkg, "string_ops.py"), "w") as f:
    f.write("def to_upper(s):\n    return s.upper()\n\ndef reverse(s):\n    return s[::-1]\n")

sys.path.insert(0, folder)

from mypackage.math_ops import add, multiply  # pyright: ignore
from mypackage.string_ops import to_upper, reverse  # pyright: ignore

print("add(5, 3) =", add(5, 3))
print("multiply(5, 3) =", multiply(5, 3))
print("to_upper('python') =", to_upper("python"))
print("reverse('python') =", reverse("python"))
