# Following are some common operators in Python
# Arithmetic Operators: +, -, *, /, %, **, //
# Example usage:
a = 10
b = 3
print("Addition:", a + b)        # 13
print("Subtraction:", a - b)     # 7

# Assignment Operators: =, +=, -=, *=, /=, %=, **=, //=
a += 5  # equivalent to a = a + 5
print("After += 5, a =", a)      # 15
print("Then *= 2, a =", a * 2)  # 30

# Comparison Operators: ==, !=, >, <, >=, <=
print("Is a equal to b?", a == b)  # False
print("Is a greater than b?", a > b)  # True

# Logical Operators: and, or, not
print("Logical AND:", (a > 5) and (b < 5))  # True
print("Logical OR:", (a < 5) or (b < 5))   # True

# Bitwise Operators: &, |, ^, ~, <<, >>
x = 5  # in binary: 0101
y = 3  # in binary: 0011
print("Bitwise AND:", x & y)  # 1 (0001)
print("Bitwise OR:", x | y)   # 7 (0111)
print("Bitwise XOR:", x ^ y)  # 6 (0110)
print("Bitwise NOT of x:", ~x) # -6 (inverts bits)

# Truth table of 'or'
print("Truth or False is", True or False)   # True
print("False or True is", False or True) # True
print("True or True is", True or True)   # True
print("False or False is", False or False) # False

# Truth table of 'and'
print("Truth and False is", True and False)   # False   
print("False and True is", False and True) # False
print("True and True is", True and True)   # True
print("False and False is", False and False) # False

print(not(True))  # False
print(not(False)) # True