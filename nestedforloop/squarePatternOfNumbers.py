#3.square pattern of numbers.

# n=5
# for i in range(n):
#     for j in range(n):  
 
#           print("*",end=' ')
#           print()

size = 5

# Outer loop for rows
for i in range(size,size+1):
    # Inner loop for columns
    for j in range(size):
        print(i, end=' ')
    print() # Move to the next line after each row
          
    