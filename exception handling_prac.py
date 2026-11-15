'''
try:
    a=int(input("Enter n1"))
    b=int(input("Enter n2"))

    res=a//b

except ValueError:
    print("Incrt value")

except ZeroDivisionError as z:
    print("cannot be zero")

except Exception as e:#common base Exception
    print("Error: ",e)

else:
    print("Result",res)
    
finally:
    print("Welcome")


##Eg:2

##raise creates or re-raises an exception

balance=int(input("Enter the amount:"))
withdraw=int(input("Enter amount a withdraw:"))

if withdraw>balance:
    raise ValueError("Invalid Balance")

balance=balance-withdraw
print("Remaining balance",balance)



##Eg:3  assert checks whether a condition is true. If the condition is false,
###Python raises AssertionError.

age=int(input("Enter your age to vote"))

assert age>18,"Age must be 18 or above"

print("Eligible to vote")


##Eg:4


try:
    print("Outer try started")

    try:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        result = a + b
        print("Result:", result)

    except ZeroAdditionError:
        print("Inner except: Cannot addition by zero!")

except ValueError:
    print("Outer except: Enter numbers only!")

finally:
    print("Program completed.")


## Eg:5


def calculate(x,y):
    print("Inside calculate function")
    result = x//y  # if divide by zero
    return result


def main():
    try:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        calculate(a,b)

    except ZeroDivisionError as z:
        print("Main function handled the error:",z)


main()



##Eg:6Exception Chaining
#Connect with another exception after an exception arise

try:
    try:
        number = int("hello")

    except ValueError as e:
        raise RuntimeError("Unable to process the customer data.")from e

except RuntimeError as e:
    print("New error:", e)
    print("Original error:", e.__cause__)


##Eg:7 Build in Exception

##1.TypeError

try:
    result="100" + 4

except TypeError as e:
    print("KeyError:",e)
'''  
##2. KeyError

try:
    student={"name": "Kowsi"}
    print(student["age"])

except KeyError as e:
    print("KeyError:", e)













    
    
