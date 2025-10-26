# what is an iterable?
# An iterable is any python object that can return as iterator using the built-in iter() function

# Example
# Lists, Tuple, Strings, Dictionaries, Sets

# iterable => which has iter method
# iterator => which has both iter and next method

# l1 = [1,2,3]
# for i in l1:
#     print(i)

# To list all metnods (and attributes) available for any python object, you can use the built-in
# dir() function

# print(dir(l1))

# x = 12
# print(dir(x))

# Internally python does
# it = l1.__iter__()
# or
# it = iter(l1)
# print(dir(it))

# print("-------------------")
# it = iter(l1)
# while True:
#     try:
#         x = next(it)
#         print(x)
#     except StopIteration:
#         break
# iterator has both iter() method and next() method

# --> Iterators and Generators in python
# 1. What is an Iterator
# An iterator is an object with a state so it remembers where it is during iteration.
# An iterator is an object that can be iterated (looped) upon - meaning you can
# traverse through all the values.
# To be an iterator, an object must implement two special methods:
# __iter__() => returns the iterator objrt itself
# __next__() =>returns the value; raises StopIteration when done.

# 2.What is a Generator?

# A generator is a simplified way of creating iterators using yield instead of manually writing __iter__ and __next__.
# Genetator functions automatically create an iterator
# Saves memory(generates items lazily - one at a time)
# State is preserved between each yield

def count_up_to(n):
    i = 1
    while i <= n:
        yield i
        i += 1

gen = count_up_to(3)
# print(gen)
# print(dir(gen))

print(next(gen))
print(next(gen))
print(next(gen))

print("--------------------------")

# List creates all items at once (eager evaluation)
# Generator produces one item at a time (lazy evaluation)

for i in range(1,4):
    print(i)


# --> What is import in python