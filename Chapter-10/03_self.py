class Employee:
   language = "Python" # this is class attribute
   salary = 1220000


   def getInfo(self):
            print(f"The language is {self.language} The salary is {self.salary}")


   #@staticmethod #  SOMETIMES  we need function that does not use self-parameter. we can define a static method 
   def greet(self):
            print("Good morning")

vishal = Employee() # create an instance (object) of Employee

vishal.greet()       # call an instance method
vishal.getInfo()      # call another instance method


# vishal.language = "java" # this is an instance attribute
# print(vishal.language, vishal.salary)

'''

o/p: 
Good morning
The language is Python The salary is 1220000
'''


# Traceback (most recent call last):
#   File "e:\Python_New\Chapter-10\03_self.py", line 16, in <module> 
#     vishal.greet()       # call an instance method
#     ~~~~~~~~~~~~^^
# TypeError: Employee.greet() missing 1 required positional argument: 'self'   when i use static method