# Q22. Write a function to find the largest element in a list.
def largest(numbers):
    big = numbers[0]
    for n in numbers:
        if n > big:
            big = n
    return big

print("Largest element:", largest([45, 12, 89, 3, 67]))
