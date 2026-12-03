# Q18. Write a function to check whether a number is prime.
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

for num in [2, 9, 17, 25]:
    if is_prime(num):
        print(num, "is prime")
    else:
        print(num, "is not prime")
