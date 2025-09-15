#2.factorial of given number

n=int(input("Enter a number:"))
factorial = 1
while n >=1:
    factorial*=n
    n-=1
# if n < 0:
#     print("factorial is not defined for negative numbers.")
# elif n == 0:
#     print("factorial of 0 is 1")
# else: 
print("Factorial is:",factorial)





