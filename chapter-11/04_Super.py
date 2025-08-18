class Employee:
    def __init__(self):
        print("Constructor of Employee call usong Super")
    a =1

class Programmer(Employee):
    def __init__(self):
        print("Constructor of Programmer call usong Super")
    b =2

class Manager(Programmer):
    def __init__(self):
        super().__init__()
        print("Constructor of Manager call usong Super")
    c =3

# o = Employee() # object create 
# print(o.a)  # Prints the a attribute
    # print(o.b) # Shows an error as there no b attrin=bute in Employee class
    
o = Programmer()   
print(o.a , o.b)

o = Manager()
print(o.a, o.b ,o.c)

'''
1
1 2
1 2 3
'''

# pass keyword it is used to the when ever the write it can be some time after are the write means continue  function some time  .
