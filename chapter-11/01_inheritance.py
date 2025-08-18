class Employee():
     company = "ITC Infotech"  
     def sho(self):
        print("The name is {self.name} and  the salary is {self.salary}")



# class Programmer:
#     def show(self):
#         print(f"The name is {self.name} and the salary is  { self.salary}")

#     def shoLanguage(self):
#         print(f"The name is {self.name} and he is  good with {self.language}")

class Programmer(Employee):   # extends class in inheritance 
    company = "ITC Infotech" 
    def show(self):

        print(f"The name is {self.name} and the salary is  { self.language}")

a= Employee()
b = Programmer()

print(a.company , b.company)

# ITC Infotech ITC Infotech