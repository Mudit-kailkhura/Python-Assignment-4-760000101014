# Q39. Write a program to modify a global variable inside a function using the global keyword.
count = 0

def increment():
    global count
    count = count + 1

print("Before:", count)
increment()
increment()
print("After:", count)
