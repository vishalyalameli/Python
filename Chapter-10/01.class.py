class Employee:
    name = "vishal"
    language ="py"  # this is class attribute
    salary = 1200000

vishal = Employee( )
vishal.name = "vishal"  # THis is an object attribute
print(vishal.name , vishal.language , vishal.salary)

vikas  =Employee()
vikas.name = "Vikas raj"
print(vikas.name, vikas.salary , vikas.language)


# here name is the object attribute and salary  and language are class attribute as they directly belong t the class
  