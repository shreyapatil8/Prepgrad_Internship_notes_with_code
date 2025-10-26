# Shallow copy and deep copy
# 1. Shallow ---->
# original = [1, 2, 3, 4, 5]

# print(id(original))

# shallow = original

# print(id(original))

# shallow[1] = 10

# print(original)
# print(shallow)

# ---> When we modify shallow copy, it modifies original list also

# ---> If you didnt want to change original list, follow following approach
import copy
# original = [1, 2, 3, 4, 5]
# print(original)
# print(id(original))
# shallow = copy.copy(original)
# print(id(shallow))
# shallow[1] = 10
# print(original)
# print(shallow)

# 2. Deep ---->
# Shallow copy create a new object, but does not copy nested objects inside it.
# Instead, it just copies reference to the original nested onjects.

# original = [[1,2],[3,4]]
# print(original)
# print(id(original))
# shallow = copy.copy(original)
# print(id(shallow))
# shallow[0][1] = 10
# print(original)
# print(shallow)

# ---> Shallow copy changes original copy also when changes made in shallow copy and if list is nested
# for that we use deep copy

# original = [[1,2],[3,4]]
# print(original)
# print(id(original))
# shallow = copy.deepcopy(original)
# print(id(shallow))
# shallow[0][1] = 10
# print(original)
# print(shallow)

# time complexity
# if the length of the list is n what is worst case to search is o(n)

original = [1,2,3,4,5]
for i in original:
    if i == 4:
        print(True)

# Dictionary--->
    # Dictionary has key value pair form of data
    # It is mutual, unordered (Python 3.6+ maintains insertion order as an implementation detail)
    # Keys must be unique and immutable (strings, numbers, tuples)
    # values can be any type = mutable or immutable