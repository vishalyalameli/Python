# dictionary methods


# items() method

marks = {
    "Vishal":100,
    "Shubham":56,
    "Rohan":23,
    0:"Vikas"
}

x= marks.items()  # o/p :  dict_items([('Vishal', 100), ('Shubham', 56), ('Rohan', 23), (0, 'Vikas')])  it can be provide some this data tuple format 
# returns a list of (key, value) tuple

print(x)

print("========================")

# keys() method

y= marks.keys()  # dict_keys(['Vishal', 'Shubham', 'Rohan', 0])
print(y)


print("=========================")


# values() method

z= marks.values()  # dict_values([100, 56, 23, 'Vikas'])  it will provide only values
print(z)


print("=================")


# update() method

marks.update({"Rohan" :50 , "Vilas" : 100})  # {'Vishal': 100, 'Shubham': 56, 'Rohan': 50, 0: 'Vikas'}  
print(marks)                                  # {'Vishal': 100, 'Shubham': 56, 'Rohan': 50, 0: 'Vikas', 'Vilas': 100}


print("===============")

print(marks.get("Vishal"))
print(marks["Vishal"])

#  both are retuen for the 100 output same but it does not same 


print("===========")

print(marks.get("Vishal2"))  # None output
print(marks["Vishal1"])      # KeyError: 'Vishal1'












