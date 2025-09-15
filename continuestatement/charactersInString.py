#3.characters in a string skipping vowels.✅

string=input("Enter the string:")
vowels="aeiouAEIOU"
result=""
for letter in string:
    if letter in vowels:
        continue
    result += letter
print (result)




