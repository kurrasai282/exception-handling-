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
  
try:
    a = [0] * (10**20)

except MemoryError:
    print("Not enough memory.")
except OverflowError:
    print("Overflow error occurred.")    
#string- index error handling 
try:
    a="hello"
    print(a[15])
except IndexError:
    print("index error")
else:
    print("index error")

finally:
    print("successful")  
      
  
#integer-zero division error handling ,valueerror handling, type error handling
try:
    num = int(input("Enter a number: "))
    result = 100 / num
    print(result)
except ValueError:
       print("Please enter a valid number.")
except ZeroDivisionError:
    print("Number cannot be zero.") 
except TypeError:   
    print("Invalid type for division.")
else:
    print("Result:", result)
finally:
    print("Execution completed.")    
    
# string-index error handling,type error handling
try:
    

    a = 10
    b = "Hello"
    print(a + b)
    name = "Python"
    print(name[10])


except IndexError:
    print("Error: String index out of range.")

except TypeError:
    print("Error: Invalid data type.")
else:
    print("No errors occurred.") 

finally:
    print("Execution completed.")

#Float – Exception Handling (ZeroDivisionError and TypeError)
try:
    a = 10.5
    b = float(input("enter a number:"))
    result = a / b
    print(result)

    c = "Hello"
    print(a + c)

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

except TypeError:
    print("Error: Cannot add float and string.")

finally:
    print("Execution completed.")
    
#List – IndexError and ValueError Handling 
try:
    numbers = [10, 20, 30]

    print(numbers[5])

    numbers.remove(50)

except IndexError:
    print("Error: List index out of range.")

except ValueError:
    print("Error: Value not found in list.")

finally:
    print("Execution completed.")
    
#Tuple – IndexError and TypeError Handling 
try:
    numbers = (10, 20, 30)

    print(numbers[5])

    numbers[0] = 100

except IndexError:
    print("Error: Tuple index out of range.")

except TypeError:
    print("Error: Tuple cannot be modified.")

finally:
    print("Execution completed.")
    
#Dictionary – KeyError and TypeError Handling
try:
    student = {"name": "John", "age": 25}

    print(student["salary"])

    result = student + 10
    print(result)

except KeyError:
    print("Error: Key not found in dictionary.")

except TypeError:
    print("Error: Invalid data type operation.")

finally:
    print("Execution completed.")
    
#Set – KeyError and TypeError Handling
try:
    numbers = {10, 20, 30}

    numbers.remove(50)

    result = numbers + 10
    print(result)

except KeyError:
    print("Error: Element not found in set.")

except TypeError:
    print("Error: Invalid data type operation.")

finally:
    print("Execution completed.")
    
#Boolean – TypeError Handling
try:
    a = True
    b = "Hello"

    result = a + b
    print(result)

except TypeError:
    print("Error: Cannot add boolean and string.")

finally:
    print("Execution completed.")
    """
#Range – IndexError and TypeError Handling.
try:
    numbers = range(1, 5)

    print(numbers[10])

    result = numbers + 10
    print(result)

except IndexError:
    print("Error: Range index out of range.")

except TypeError:
    print("Error: Invalid data type operation.")

finally:
    print("Execution completed.")