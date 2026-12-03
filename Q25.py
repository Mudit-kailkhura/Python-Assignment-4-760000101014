# Q25. Write a function to find the length of a string without using the len() function.
def string_length(s):
    count = 0
    for ch in s:
        count += 1
    return count

print("Length of 'Python':", string_length("Python"))
