print("Welcome to calculator 0.5")
opp = input("Do you want to continue? Y/N:").lower()
if opp == "y".lower():
        pass
print("To exit, press q at any time")

while True:        
    num1 = int(input("Enter first number:"))
    num2 = int(input("Enter second number:"))
    opp = input("Add / Subtract / Multiply / Divide?".lower())
    if opp != (1, 2, 3, 4, "+", "-", "*", "/"):
        print("Please use add, subtract, multiply, divide or = - * /")
    if opp == "Add":
        sum = num1 + num2
        
    if opp == "Subtract":
        sum = num1 - num2
        
    if opp == "Multiply":
        sum = num1 * num2
        
    if opp == "Divide":
        sum = num1 / num2
    if opp == "+":
        sum = num1 + num2
    if opp == "-":
        sum = num1 - num2
    if opp == "*":
        sum = num1 * num2
    if opp == "/":
        sum = num1 / num2
    print(sum)



    