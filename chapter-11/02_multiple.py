class Employee():
     company = "ITC Infotech"  
     name = "default name"
     def show(self):
        print(f"The name is {self.name} and  the salary is {self.company}")

class coder:
    language = "Python"
    def printLanguage(self):
        print(f"Out of all language here is your language : {self.language}")



class Programmer(Employee, coder):   # extends class in inheritance 
    company = "ITC Infotech" 
    def showLanguage(self):

        print(f"The name is {self.company} and the salary is  { self.language}")

a= Employee()
b = Programmer()


b.show()
b.printLanguage()
b.showLanguage()

#print(a.company , b.company)

# ITC Infotech ITC Infotech


# O/P:

# The name is default name and  the salary is ITC Infotech
# Out of all language here is your language : Python
# The name is ITC Infotech and the salary is  Python