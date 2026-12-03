# Q19. Write a function to check whether a string is a palindrome.
def is_palindrome(s):
    s = s.lower()
    return s == s[::-1]

for word in ["madam", "python", "level"]:
    if is_palindrome(word):
        print(word, "is a palindrome")
    else:
        print(word, "is not a palindrome")
