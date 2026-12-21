# Write a program to display
# 1. Data type
# 2. Memory address
# 3. Size in bytes
# of a variable entered by the user

import sys

A = 20
B = "Python"
C = input("Enter a value : ")

print(A)
print(B)
print(C)

# Data type
print("Data type of A : ",type(A))
print("Data type of B : ",type(B))
print("Data type of C : ",type(C))

# Memory Address
print("Memory Address of A : ",id(A))
print("Memory Address of B : ",id(B))
print("Memory Address of C : ",id(C))

# Size in bytes
print("Size in bytes of A : ",sys.getsizeof(A))
print("Size in bytes of B : ",sys.getsizeof(B))
print("Size in bytes of C : ",sys.getsizeof(C))


