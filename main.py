Number = input("Enter a number: ")
reverseNumber = str(Number)[::-1]
if Number == reverseNumber:
    print(f"{Number} is a palindrome number")
else:
    print(f"{Number} isnt a palindrome number")   