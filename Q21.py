# Q21. Write a function to calculate the sum of digits of a number.
def sum_of_digits(n):
    total = 0
    n = abs(n)
    while n > 0:
        total += n % 10
        n = n // 10
    return total

print("Sum of digits of 1234:", sum_of_digits(1234))
