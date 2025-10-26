# What is try-expect in python?
# Python uses try-except blocks to handle errors (expection) that may occur during program
# execution without crashing the program.

# why us it?

# To gracefully handle

# try:
    # code that may raise an error
# except SomeException:
    # code to handle the exception

# Example
# print(10/0)

# try:
#     a = 10/0
# except ZeroDivisionError:
#     print("You can't divide by zero")
# print("I learned exception today")
# print("The result of the division is completed")

# try:
    # a = 10/0
    # x = int("abc")
    # x = a
# except ValueError:
#     print("Invalid conversion to integer")
# except ZeroDivisionError:
#     print("You can't divide by zero")
# except Exception as e:
#     print(f"The error raise during the program is :{e}")
# print("I learned exception today")

try:
    x = 10/0
except ZeroDivisionError:
    print("You can't divide by zero")
else:
    print(f"Success ! Result is {x}")
finally:
    print("Program execution completed")

# Raising Exceptions manually
# you can raise your own exceptions using raise

age = -1
if age < 0:
    raise ValueError("Age cannot be negative")