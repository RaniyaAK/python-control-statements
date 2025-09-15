#4.reverse a given number.✅

num = int(input("Enter the number:"))

reversed_num = 0

while num > 0:
     
     digit = num % 10
     reversed_num = (reversed_num * 10) + digit
     num //= 10 

print ("Reverse of the number is:",reversed_num)