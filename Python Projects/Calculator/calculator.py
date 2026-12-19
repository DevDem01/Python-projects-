import calculator_logo

print(calculator_logo.logo)


def add(num1,num2):
    """This function adds the two numbers provided together"""
    return num1+num2

def sub(num1,num2):
    """This function substracts the two numbers provided """
    if num1>num2:
        return num1-num2
    return num2-num1

def multi(num1,num2):
    """This function multiplies the two numbers provided"""
    return num1*num2

def div(num1,num2):
    """This function divides two numbers provided"""
    return num2/num1

function={"+":add,
          "-":sub,
          "/":div,
          "*":multi}

go=True
while go:
    
    number1=int(input("What is the first number: "))
    for op in function:
        print(op)
    operation=input("Select your operation or C to stop: ").lower()
    if operation not in function:
        break 
    number2=int(input("Enter your second number: "))
    func=function[operation]
    print(f"Result: {func(number1,number2)}")
    print("\n"*20)


