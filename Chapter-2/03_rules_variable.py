# this is all correct for python 3.10 and below
a = 1
aaa = 2.0
harry = "Mr. Potter"
_harry123 = True
none_type_variable = None
# but this is incorrect
# 1a = 1
# harry-potter = "Mr. Potter"
# @harry = True
# none type variable = None
# because variable names cannot start with a number,
# cannot contain hyphens or special characters (except _),
# and cannot contain spaces.
# Variable names are case-sensitive
A = 5
a = 10
print(A)  # prints 5
print(a)  # prints 10
# Variable names cannot be the same as Python reserved keywords
# for example, the following would be incorrect:
# def = 5
# class = "MyClass"
# if = True
# because def, class, and if are reserved keywords in Python.
# Valid variable names
my_variable = 10
myVariable = 20
_my_variable = 30
myVariable123 = 40
print(my_variable, myVariable, _my_variable, myVariable123)
# Invalid variable names (uncommenting these will cause errors)
# 2nd_variable = 50
# my-variable = 60
# my variable = 70
# @myvariable = 80  
