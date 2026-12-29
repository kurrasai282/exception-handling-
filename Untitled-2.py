# zero division error handling
"""
try:
     a=10
     b=0
     result = a / b
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
finally:
    print("Execution completed.")
    
try:
    a=int(input("Enter a number: "))
    b=int(input("Enter another number: "))
    result = a / b
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")    

else:
    print("The result is:", result)
finally:
    print("Execution completed.")
    ""
#type error handling
try:
    a = 10
    b = "5"
    result = a + b
except TypeError:
    print("Error: Incompatible types for addition.")
finally:
    print("Execution completed.")
    ""
try:
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    result = a + b
except TypeError:
    print("Error: Incompatible types for addition.")    
else:
    print("The result is:", result) 
finally:
    print("Execution completed.")
        ""
#value erroe handling
try:
    a=int("hello")
    b=int("100")
    c= a+b
    print(c)
except ValueError:
    print("value error")
else:
    print("value")
finally:
    print("successful")
    ""
# name error handling
name = "John"


try:
    print(age)
except NameError:
    print("Variable not found.")
finally:
    print("Execution completed.")   """
""" index error handling
try:    
    list=[10,20,30]
    print(list[3])
except IndexError:
    print("Index out of bounds.")
finally:
    print("Execution completed.")
    
    key error handling  

student = {
    "name": "John",
    "age": 25,
    "course": "Python"
}

try:
    print(student["city"])

except KeyError:
    print("Error: Key does not exist.")

print("Program completed.")


#attribute error handling
class Student:
    def __init__(self):
        self.name = "Rahul"

student = Student()

try:
    print(student.age)

except AttributeError:
    print("Error: Student age attribute does not exist.") 

filenot found error handling
try:
    file = open("data.txt", "r")
    content = file.read()
    print(content)

except FileNotFoundError:
    print("Error: File not found.")
    
permission error handling   
try:
    file = open("data.txt", "w")
    file.write("Hello, World!")
    file.close()

except PermissionError:
    print("Error: Access denied.")
    
module not found error handling
try:
    import pandas
    print("Pandas module imported successfully.")

except ModuleNotFoundError:
    print("Error: Required module is not installed.")
    
import error handling   
try:
    from math import addition

except ImportError:
    print("Error: Unable to import the requested function.")

syntax error handling   
try:
    result = eval("10 +")
    print(result)

except SyntaxError:
    print("Error: Invalid Python syntax.")
    
overflow error handling

import math

try:
    result = math.exp(1000)
    print(result)

except OverflowError:
    print("Error: Number is too large.")

recursion error handling    
def hello():
    hello()

try:
    hello()

except RecursionError:
    print("Error: Maximum recursion depth exceeded.")

stop iteration error handling   
numbers = iter([10, 20])

try:
    print(next(numbers))
    print(next(numbers))
    print(next(numbers))

except StopIteration:
    print("No more items available.")
    
    assertion error handling    
try:
    age = 15
    assert age >= 18

except AssertionError:
    print("Error: Age must be 18 or above.")
  memory error handling or overflow error handling
  """
try:
    a = [0] * (10**20)

except MemoryError:
    print("Not enough memory.")
except OverflowError:
    print("Overflow error occurred.")    