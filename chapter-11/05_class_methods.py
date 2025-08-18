class Employee:
    a =1

    @classmethod
    def show(cls):
        print(f" The class attribute of a is {cls.a}")

e=Employee()
e.a = 45
e.show()


# o/p:
# The class attribute of a is 1

#@classmethod decorator is used to create a class method

