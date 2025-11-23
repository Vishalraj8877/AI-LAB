# Inbuilt functions and methods on List

# Creating a list
numbers = [10, 20, 30, 40, 50]

# Inbuilt functions
print("Length of list:", len(numbers))           # len() - Returns number of elements
print("Maximum element:", max(numbers))          # max() - Returns largest element
print("Minimum element:", min(numbers))          # min() - Returns smallest element
print("Sum of elements:", sum(numbers))          # sum() - Returns sum of all elements
print("Sorted list:", sorted(numbers, reverse=True))  # sorted() - Returns sorted list

# List methods
numbers.append(60)          # append() - Adds an element at the end
numbers.insert(2, 25)       # insert() - Adds an element at a specific position
numbers.remove(40)          # remove() - Removes first occurrence of value
numbers.pop()               # pop() - Removes last element
numbers.reverse()           # reverse() - Reverses the list
numbers_copy = numbers.copy()  # copy() - Returns a shallow copy of list

print("Modified List:", numbers)
print("Copied List:", numbers_copy)
# Inbuilt functions on Tuple

marks = (80, 92, 75, 60, 92)

print("Length of tuple:", len(marks))        # len() - Returns number of elements
print("Maximum:", max(marks))                # max() - Returns largest value
print("Minimum:", min(marks))                # min() - Returns smallest value
print("Count of 92:", marks.count(92))       # count() - Counts occurrences
print("Index of 75:", marks.index(75))       # index() - Returns first index of given element
# User-defined function to find average of list elements
def find_average(lst):
    return sum(lst) / len(lst)

# User-defined function to print elements of tuple
def display_tuple(tup):
    print("Tuple elements are:", end=" ")
    for item in tup:
        print(item, end=" ")
    print()

# Using functions
my_list = [5, 10, 15, 20, 25]
my_tuple = ("Apple", "Banana", "Cherry")

print("Average of list:", find_average(my_list))
display_tuple(my_tuple)
