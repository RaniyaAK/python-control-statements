#3.breaks when a is found.✅

string=input("Enter the string:")
tosearch="a"
for letter in string:
    if letter in tosearch:
        break
else:
    print("a is not found in the given string")