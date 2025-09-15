#5.sum of digits of given number.✅

num=int(input("Enter the number:"))

sum=0

while num > 0:
     
     digit = num % 10
     sum += digit
     num //= 10 

print("Sum of digits is:",sum)