# Demonstrating Fundamental Data Types in Python


a = 10               
b = 3.14             
c = 2 + 3j           

# Sequence Types
s = "Hello, Vishal!" # string
l = [1, 2, 3, 4, 5]  # list
t = (10, 20, 30)     # tuple

# Mapping Type
d = {"name": "Vishal", "course": "MCA", "semester": 1}

# Set Types
st = {1, 2, 3, 4, 5}          # set
fst = frozenset({10, 20, 30}) # frozenset

# Boolean Type
flag = True

# None Type
n = None

# Displaying all with type()
print("Integer:", a, "| Type:", type(a))
print("Float:", b, "| Type:", type(b))
print("Complex:", c, "| Type:", type(c))
print("String:", s, "| Type:", type(s))
print("List:", l, "| Type:", type(l))
print("Tuple:", t, "| Type:", type(t))
print("Dictionary:", d, "| Type:", type(d))
print("Set:", st, "| Type:", type(st))
print("Frozen Set:", fst, "| Type:", type(fst))
print("Boolean:", flag, "| Type:", type(flag))
print("None:", n, "| Type:", type(n))
