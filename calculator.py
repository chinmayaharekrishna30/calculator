# num1 = float (input("enter your first number " ))
# n = int (input ("enter how many operator do you want to use "))
# for i in range (n) :
#     operator = input ("enter you operatot (+,-,*,/)")
#     num2 = float (input("entar your second number "))

# if operator == "+" :
#     print ("result", num1 + num2)
# elif operator == "-" :
#     print ("result", num1 - num2)   
# elif operator == "*" :
#     print ("result", num1 * num2)
# elif operator == "/" :
#     print ("rusult",num1 / num2)
# else :
#     print ("not a operator")







result = float(input("Enter first number: "))

n = int(input("How many operations do you want to perform? "))

for i in range(n):
    operator = input("Enter operator (+, -, *, /): ")
    number = float(input("Enter next number: "))

    if operator == "+":
        result += number
    elif operator == "-":
        result -= number
    elif operator == "*":
        result *= number
    elif operator == "/":
        if number != 0:
            result /= number
        else:
            print("Cannot divide by zero")

print("Final Result =", result)  
