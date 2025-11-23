# Demonstrating Set Functions/Methods in Python

# Creating sets
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print("Original Set A:", A)
print("Original Set B:", B)

# i) add() – Adds a single element to the set
A.add(7)
print("\ni) After add(7):", A)

# ii) update() – Adds multiple elements to the set
A.update([8, 9, 10])
print("ii) After update([8, 9, 10]):", A)

# iii) copy() – Returns a shallow copy of the set
C = A.copy()
print("iii) Copy of A:", C)

# iv) pop() – Removes and returns a random element
removed_element = A.pop()
print("iv) After pop():", A, " (Removed:", removed_element, ")")

# v) remove() – Removes a specific element (raises error if not found)
A.remove(9)
print("v) After remove(9):", A)

# vi) discard() – Removes a specific element (no error if not found)
A.discard(15)   # 15 is not present, but no error
print("vi) After discard(15):", A)

# vii) clear() – Removes all elements from the set
temp = A.copy()
temp.clear()
print("vii) After clear():", temp)

# viii) union() – Returns a set containing all elements from both sets
print("viii) A union B:", A.union(B))

# ix) intersection() – Returns a set containing common elements
print("ix) A intersection B:", A.intersection(B))

# x) difference() – Returns elements present in A but not in B
print("x) A difference B:", A.difference(B))
