a = int(input("Enter a number : "))
b = int(input("Enter second number : "))
operator = input()
if operator == "+":
    print("Result : ",a+b)
elif operator == "-":
    print("Result : ",a-b) 
elif operator == "*":
    print("Result : ",a*b)
elif operator == "/":
    if b == 0:
        print("N/a")
    else:
        print("Result : ",a/b)    
elif operator == "%":
    print("Remainder of a/b : ",a%b)
else:
    print("Invalid operator")    
                      