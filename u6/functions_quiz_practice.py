"""
Parameter:
- A variable in the parenthesis of the function definion, a placeholder for the data the function is expecting

Argument: 
- the actual value put into the function when it is called

Similarities:
- Both hold data that enters into a function so the function's code can work with it. 

Differences: 
- Paramater is the name for the variable, arguement is the actual data passed into it.

"""

# 2.

def return_42():
    return 42

#3.  A return is differen from printing it out beecause it dosent print the value out, it returns the value that the function calculates. Return sends the value back to whomever called the function so you can do whatever with it, print it, etv. 

def hello():
    print("hello")

def greet(name):
    print(f"Hello, {name}"

def sum(a, b):
    return a + b

def voting_age(age):
    if age >= 18:
        return True
    else
        return False

def total(n):
    total = 0
    for i in range(n):
        total += float(input("Enter a number:")) 
    return total
