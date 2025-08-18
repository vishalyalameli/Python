class Employee:
   name= "vishal"
   language = "Python" # this is class attribute
   salary = 1220000

   def __init__(self,name, salary , language): # constructor   # dunder method which is automatically called   and it can be start double underscore
          #print(" I am creating object")
          self.name = name
          self.salary = salary
          self.language = language
          print(" I am creating object")


    


   def getInfo(self):
            print(f"The language is {self.language} The salary is {self.salary}")


   @staticmethod #  SOMETIMES  we need function that does not use self-parameter. we can define a static method 
   def greet(self):
            print("Good morning")



vishal = Employee("vishal",1330000,"JavaScript") # create an instance (object) of Employee  and in parameter instance method
vishal.name= "vishal"
print(vishal.name,vishal.salary, vishal.language)

#  I am creating object
# vishal 1330000 JavaScript