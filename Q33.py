# Q33. Write a function that accepts a list as an argument and returns its largest element.
def largest_in_list(lst):
    big = lst[0]
    for n in lst:
        if n > big:
            big = n
    return big

print("Largest element:", largest_in_list([5, 91, 23, 47, 8]))
