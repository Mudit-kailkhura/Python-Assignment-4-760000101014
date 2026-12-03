# Q34. Write a function that accepts a string and returns the number of uppercase and lowercase characters.
def count_case(s):
    upper = 0
    lower = 0
    for ch in s:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
    return upper, lower

u, l = count_case("Hello World Python")
print("Uppercase characters:", u)
print("Lowercase characters:", l)
