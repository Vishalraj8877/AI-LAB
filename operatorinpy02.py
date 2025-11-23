# Demonstrating Operators in Python

a = 10
b = 3

print("Arithmetic Operators:")
print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a / b =", a / b)
print("a % b =", a % b)
print("a // b =", a // b)
print("a ** b =", a ** b)

print("\nRelational Operators:")
print("a > b =", a > b)
print("a < b =", a < b)
print("a == b =", a == b)
print("a != b =", a != b)

print("\nLogical Operators:")
print("(a > 5) and (b < 5):", (a > 5) and (b < 5))
print("(a > 5) or (b > 5):", (a > 5) or (b > 5))
print("not(a > 5):", not (a > 5))

print("\nAssignment Operators:")
x = a
x += b
print("x after x += b:", x)

print("\nBitwise Operators:")
print("a & b =", a & b)
print("a | b =", a | b)
print("a ^ b =", a ^ b)

print("\nMembership Operators:")
list1 = [1, 2, 3, 10]
print("Is 10 in list1?", 10 in list1)
print("Is 5 not in list1?", 5 not in list1)

print("\nIdentity Operators:")
print("a is b:", a is b)
print("a is not b:", a is not b)
# Demonstrating Conditional Statements

num = int(input("Enter a number: "))

if num > 0:
    print("The number is Positive.")
elif num == 0:
    print("The number is Zero.")
else:
    print("The number is Negative.")

# Example using logical condition
if num % 2 == 0 and num != 0:
    print("It is also an Even number.")
elif num != 0:
    print("It is an Odd number.")
