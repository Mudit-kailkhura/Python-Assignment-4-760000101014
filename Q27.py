# Q27. Write a function that accepts three numbers and returns the greatest number.
def greatest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

print("Greatest number:", greatest(12, 56, 34))
