# sets 

# A set is an unordered collection of unique, immutable elements.
# sets are mutable (you can add/remove items).
# Like a mathematical set : no duplicates.
# Unordered : no index, no slices

# my_set = set()
# print(type(my_set))
# print(my_set)

# my_set = {} # In this way we can't create empty set
# print(type(my_set))
# print(my_set)

# my_set = {1,2,6,3,4,5,2,3}
# print(type(my_set))
# print(my_set)

my_set = {1,2,3}
my_set.add(4)
my_set.update([5,6])
# my_set.remove(10) #raises error if not found
my_set.discard(10)
my_set.discard(2)
my_set.pop()
print(my_set)


# union
# intersetion
# difference
# symmetric difference

# nums = [1,2,3,4,5,6,7,8,9,10]
# my_list = []
# for n in nums:
#     my_list.append(n*n)
# print(my_list)

# my_list = [n*n for n in nums]
# print(my_list)

# my_list = []
# for n in nums:
#     if(n%2 == 0):
#         my_list.append(n)
# print(my_list)

# word = 'abcd'
# number = '0123'
# my_list = []
# for i in word:
#     for j in number:
#         my_list.append((i,j))

# print(my_list)

# my_list = []
# for letter in 'abcd':
#     for num in range(4):
#         my_list.append((letter, num))

# print(my_list)

# list comprehension
# my_list = [(letter, num) for letter in 'abcd' for num in range(4)]
# print(my_list)

# dictionary Comprehension

# names = ['Bruce', 'Clark', 'Peter', 'Logan', 'Wade']
# heros = ['Batman', 'Superman', 'Spidarman', 'Wolverine', 'Deadpool']

# for i in zip(names, heros):
#     print(i)

# converting lists into dictionary
# my_dict = {}

# for name, hero in zip(names, heros):
#     my_dict[name] = hero

# print(my_dict)

# comprehensed
# my_dict = {name:hero for name, hero in zip(names, heros)}
# my_dict

# set comprehension
nums = [1,1,2,1,3,4,3,4,5,5,6,7,8,7,9,9]
# my_set = set()
# for n in nums:
#     my_set.add(n)

# print(my_set)

# my_set = {n for n in nums }
# print(my_set)

original = {'a':1, 'b':2, 'c':3}
filtered = {(k,v) for (k,v) in original.items() if v>1}
print(filtered)