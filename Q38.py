# Q38. Write a program to demonstrate the difference between local and global variables having the same name.
x = 100  # global x

def show():
    x = 5  # local x (separate from the global x)
    print("Inside function (local x):", x)

show()
print("Outside function (global x):", x)
