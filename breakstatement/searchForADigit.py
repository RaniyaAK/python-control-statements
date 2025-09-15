#2.search for a digit in a given number and breaks when found.✅

number=int(input("Enter the number:"))
tosearch=int(input("Enter the digit to search:"))
for digit in str(number):
    if int(digit) == tosearch:
        break
else:
    print("Not found")


