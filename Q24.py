# Q24. Write a function to count vowels in a given string.
def count_vowels(s):
    count = 0
    for ch in s.lower():
        if ch in "aeiou":
            count += 1
    return count

print("Vowels in 'Programming':", count_vowels("Programming"))
