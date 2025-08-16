class Employee:
   language = "Python" # this is class attribute
   salary = 1220000


   def getInfo(self):
            print(f"The language is {self.language} The salary is {self.salary}")

   def greet(self):
            print("Good morning")

vishal = Employee() # create an instance (object) of Employee

vishal.greet()       # call an instance method
vishal.getInfo()      # call another instance method


# vishal.language = "java" # this is an instance attribute
# print(vishal.language, vishal.salary)

