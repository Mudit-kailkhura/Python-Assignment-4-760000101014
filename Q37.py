# Q37. Write a program to demonstrate the use of global variables inside a function.
x = 50  # global variable

def show():
    print("Inside function, global x =", x)

show()
print("Outside function, x =", x)
