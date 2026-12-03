# Q32. Write a function to demonstrate variable-length arguments using *args.
def total(*args):
    result = 0
    for n in args:
        result += n
    return result

print("Sum of 1, 2, 3:", total(1, 2, 3))
print("Sum of 10, 20, 30, 40, 50:", total(10, 20, 30, 40, 50))
