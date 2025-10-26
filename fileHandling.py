# File handling allows you to create, read, write, append and delete files on your system using python

# file handling modes
# Mode          Description
# 'r'           Read (file must exist)
# 'w'           Write (creates new file or overwrites)
# 'a'           Append (adds to the end of the file)
# 'r+'          Read and write

# Reading from a file

# file = open('demo.txt', 'r')
# content = file.read()
# print(content)
# file.close()

# other methods
# file = open('demo.txt', 'r')
# content = file.readline()
# print(content)
# file.close()

# file = open('demo.txt', 'r')
# content = file.readlines()
# print(content)
# file.close()

# file = open('demo.txt', 'r')
# while True:
#     line = file.readline()
#     if not line:
#         break
#     print(line.strip())

# file.close()

# Write to a file

# file = open("sample.txt", "w")
# file.write("Hello world\n")
# file.write("I learned file handling today")
# file.close()

# Append to a file
# file = open("sample.txt", "a")
# file.write("\nHello world")
# file.close()

# file = open("sample.txt", "a")
# print(file.name)
# print(file.mode)
# print(file.closed)
# file.close()
# print(file.closed)

# context manager:
# when we use this way we dont need to close file manually. This is the advantage. 
with open("sample.txt", "r") as file:
    data = file.read()
    print(data)