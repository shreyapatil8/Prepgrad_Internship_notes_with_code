# what is function
# A function is a reusable block of code that preform a specific type

# syntax
value = None
def function_name(parameters):
    """optional docstring"""
    # code block
    return value

# 2. Why use functions?

# 1)Reusability
# 2)Modularity
# 3)Cleaner code
# 4)Easier debugging

# Reusability
# name = 'kishor'
# print(f"hello, {name}")

# function defination
# def greet(name):
#     print(f"hello, {name}")

# greet("shreya")
# greet("Rajguru")
# greet("Shrisha")

# modularity
# what is means : Breaking a large program into smaller, manageable parts(modules).
# why it's helpful : Make the code organized, maintainable and easier to understand.

def input_data():
    # code to take input
    pass

def process_data():
    # code to process data
    pass

def display_reuslt():
    # code to display result
    pass

input_data()
process_data()
display_reuslt()

# cleaner code
# what it means : If there's a bug, you can isolate it within
# a specific function rather than searching through the entire code
# why it's helpful : faster error identification and resolution

# def calculate_area(radius):
#     return 3.14*radius*radius

# Easier debugging
# What it means : If there's a bug, you can isolate it within a specific function

# def divide(a,b):
#     if b == 0:
#         return "Error : Division by zero"
#     return a/b

# print(divide(10,2))
# print(divide(10,0))

# defining and calling function

# def greet():
#     print("Hello World")
#     return "function got executed"

# data = greet

# print(greet()) #calling function
# print(data())

# print("------------------------")

# r1 = data()
# r2 = greet()

# print("r1 --> ",r1)
# print("r2 --> ",r2)

# 4. Parameters and Arguments
# parameters : variables in the function defination
# Arguments : values passed to the function

# def greet(name): # name is parameter
#     print(f"hello, {name}")

# greet("kishor") #"kishor is argument"

# Return statement
# def add(x,y):
#     return x+y

# result = add(3,2)
# print(result)

# Types of Arguments
# a) Positional arguments

# def divide(x,y):
#     return x/y

# print(divide(10,2)) # x = 10, y = 2

# b) keyword arguments
# print(divide(y=2, x=10))

# c) default arguments
# def divide(x,y=2):
#     return x/y

# print(divide(100))
# print(divide(100,10))

# d) variable length arguments
# *args -> Non-keyworded variable arguments (tuple)

# def add_all(*args):
#     return sum(args)

# print(add_all(1,2,3,4,5,6,7,8,9,10))
# print(add_all(*[1,2,3,4,5]))

# **kwargs -> keyworded variable arguments (dict)

# def print_details(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key} : {value}")

# print_details(name="bob", age=30)

# 7. Nested function
# function inside another function

# def outer():
#     def inner():
#         print("inner function")
#     inner()

# outer()

# Anonymous functions (Lambda)
# Short function using the lambda keyword.

# square = lambda x:x*x
# print(square(5))

# with map
# Apply a function to every element in a list

# nums = [1,2,3,4,5]
# l1 = [i*i for i in nums]
# print(l1)

# squared = list(map(lambda x:x*x, nums))
# print(squared)

# with filter()
# filter elements based on condition:

# nums = [1,2,3,4,5,6,7,8,9,10]

# l1 = [i*i for i in nums if i % 2 == 0 ]
# print(l1)

# squared = list(filter(lambda x:x%2==0, nums))
# print(squared)

# squared = list(map(lambda x:x*x, filter(lambda x:x%2 == 0, nums)))
# print(squared)

# def add(a,b):
#     return a+b

# def sub(a,b):
#     return a-b

# def mul(a,b):
#     return a*b

# def operate(func, x, y):
#     return func(x,y)

# print(operate(add, 1, 2))
# print(operate(sub, 5, 3))
# print(operate(mul, 10, 5))

# function calling itself

# def factorial(n):
#     if n == 1:
#         return 1
#     return n*factorial(n-1)

# ans = factorial(5)
# print(ans)

# use of pass
# when function body is not yet written

def func(x,y):
    pass

# --> Docstring
# used to document a function

# def add(x,y):
#     """
#     Adds two numbers
#     The two numbers must be integer
#     it return the result
#     """
#     return x+y

# print(add.__doc__)

# --> Scope in function
# First : Python's Variable scope levels
# Python variables exist in different namespace(scopes):

# Local (L) Inside the current function
# Enclosing (E) The outer function's scope (when dealing with nested functions)
# Global (G) Top-level of hte module
# Built-in (B) Python built-in names like len, range

# This is known as LEGB Rule - Python searches variables in this order.

# x = 5 # global

# def example():
#     x = 10 # local
#     print(x)

# example()
# print(x)

# --> Function Annotations
# Used for type hints.

# def add(x:int ,y:int) -> int:
#     return x+y

# print(add(1,2))
# print(add('1', '2'))

# --> First-class functions in python
# In python, functions are first-class citizens.

# You can:
# Assign them variable
# Pass them as argument
# Return them from other functions

# Assign them to variables

# def greet(name="kishor"):
#     return f"Hello, {name}"

# say_hello = greet # Function assigned to another variable

# print(say_hello)
# print(greet("shreya"))

# print(say_hello("world"))
# print(greet("shreya"))

# Pass them as arguments

# def shout(text):
#     return text.upper()

# def wispher(text):
#     return text.lower()

# def speak(func, message):
#     return func(message)

# print(speak(shout, "Hii"))
# print(speak(wispher, "Hii"))

# --> Returning a function from another function

# def outer():
#     def inner():
#         print("Inner Function")
#     return inner

# f = outer()
# print(f)

# A closure is a function that:
# Has access to variables from its enclosing scope
# Remembers those variables even after the outer function has finished execution

# def outer():
#     x = 5
#     def inner():
#         y = 10
#         print("x = ",x)
#         print("y = ",y)
#     print("x = ",x)
#     return inner

# f = outer()
# f

# --> What is a Decorator?
# A decortor is a function that modifies the behavior of another function
# or class without changing its source code.

# It's a powerful tool used for:
# Logging
# Access control
# Caching
# Timing execution
# Reusability of pre/post logic

# def my_decorator(func):
#     def wrapper():
#         print("before function call")
#         func()
#         print("After function call")
#     return wrapper

# @my_decorator
# def say_hello():
#     print("Hello")

# say_hello()

# def logger(func):
#     def wrapper():
#         print("wrapper function got executed first")
#         return func()
#     return wrapper

# @logger
# def add():
#     sum_ = 5+6
#     print(f"The sum of two number is {sum_}")

# add()



