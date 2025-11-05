# Create identity matrix = 3
size = 4
identity = [[1 if i==j else 0 for j in range(size)] for i in range(size)]
print(identity)
# outputs the number 1 if i equals j, otherwise it outputs the number 0
