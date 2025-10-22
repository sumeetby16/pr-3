a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(f"Before swapping:\na = {a}\nb = {b}")
a = a + b
b = a - b
a = a - b
print(f"After swapping:\na = {a}\nb = {b}")