# List --->
# - List is mutable

# l1 =[]
# print(l1)
# print(type(l1))

# l2 = list()
# print(l2)
# print(type(l2))

l3 = [1,2,3,4,5]
# print(l3)
# print(type(l3))
# print(id(l3))

# l3[2] = 10
# print(l3)
# print(type(l3))
# print(id(l3))

# from the list give me the last value where len of list is unkown
# print(l3[-1])

# for i in l3:
#     print(i)

# print all the value using range function --> range(start, end, step)

# l1 = [1,2,3,4,5]
# for i in range(0,5):
#     print(i)

# for i in range(len(l1)):
#     print(l1[i])

# write a porgram to check if the value exist in the list
#example :
# input 5 it return True
# input 6 it return false

# target = 6

# for i in l1:
#     if l1[i] == target:
#         print(True)
#         break
# else:
#     print(False)

# for i in range(len(l1)):
#     if l1[i] == target:
#         print(True)
#         break
# else:
#     print(False)

# Nested list
# l1 = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]

# print(l1[2][2])

# for i in l1:
#     print(i)

# for i in l1:
#     for j in i:
#         print(j)

# list inbuilt functions
# count
# index
# pop
# append
# insert(index, object)

l1 = [100,200,150,100]
# print(l1.count(100))
# print(l1.count(150))
# print(l1.index(150))
# print(l1.index(100)) # it returns first occurence
# print(l1.pop())
# print(l1)
# print(l1.append(500))
# print(l1)

print(l1.sort())
print(l1)

# q. what is append and extend