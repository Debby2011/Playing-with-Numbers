Num1 = int(input("Enter a number: "))
Num2 = int(input("Enter the second number: "))
smallNumber = Num1
largeNumber = Num2
while(smallNumber):
    numberStore=smallNumber
    smallNumber = largeNumber % smallNumber
    largeNumber = numberStore

print(f"The Highest Common Factor is {largeNumber}")    
