# Demonstrating Iterative Statements in Python

print("Using for loop:")
for i in range(1, 6):
    print("Number:", i)

print("\nUsing while loop:")
count = 1
while count <= 5:
    print("Count =", count)
    count += 1

print("\nUsing nested loop:")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"({i},{j})", end="  ")
    print()
# Demonstrating Control Transfer Statements

print("Using break statement:")
for i in range(1, 10):
    if i == 5:
        break
    print(i, end=" ")
print("\nLoop exited when i = 5")

print("\nUsing continue statement:")
for i in range(1, 10):
    if i == 5:
        continue
    print(i, end=" ")
print("\nNumber 5 skipped.")

print("\nUsing pass statement:")
for i in range(1, 6):
    if i == 3:
        pass  # does nothing, just a placeholder
    else:
        print("Processing:", i)
