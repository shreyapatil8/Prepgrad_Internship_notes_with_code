# What is a class?
# A class is a Blueprint for creating objects(instances). 
# It defines attributes (data) and methods(functions) that the created objects will have.

# What is an Instance?
# An instance is a concrete object created from a class.
# It has it own copy of instance variables, but shares class variables.

# Syntax

# class Employee:
#     pass

# emp_1 = Employee()
# emp_2 = Employee()

# print(emp_1)
# print(emp_2)

# emp_1.first = 'Shreya'
# emp_1.last = 'Patil'
# emp_1.email = 'patilshreya3110@gmail.com'
# emp_1.pay = 50000

# emp_2.first = 'user'
# emp_2.last = 'test'
# emp_2.email = 'usertest@gmail.com'
# emp_2.pay = 60000

# print(emp_1.email)
# print(emp_2.email)

# DRY -> Don't repeat yourself

# --> Constructor and instance variable

# class Employee:
#     def __init__(self, first, last, pay):
#         self.first = first
#         self.last = last
#         self.pay = pay
#         self.email = first + last + '@gmail.com'


# emp_1 = Employee('shreya', 'patil', 50000)
# emp_2 = Employee('user', 'test', 60000)

# print(emp_1.email)
# print(emp_2.email)

# class variables

class Employee:

    raise_amount = 1.04

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + last + '@gmail.com'

    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amount)

# emp_1 = Employee('shreya', 'patil', 50000)
# emp_2 = Employee('user', 'test', 60000)

# print(emp_1.pay)
# emp_1.apply_raise()
# print(emp_1.pay)

# print(emp_2.raise_amount)
# print(emp_2.raise_amount)
# print(emp_2.raise_amount)

# Method Resolution Order
