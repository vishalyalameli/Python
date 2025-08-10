s= {1,5,32,54,5,5,5, "Harry"}

print(s,type(s))  # {32, 1, 'Harry', 5, 54} <class 'set'>


s.add(566)

print(s, type(s)) # {32, 1, 5, 54, 566, 'Harry'} <class 'set'>

print("====================")

s= {1,8,2,3}
print(len(s))  # 4 length return length of the set


print("=============")

s= {1,8,2,3}

s.remove(1)
print(s,type(s))  # {8, 2, 3} <class 'set'>


print("============")

pop()
clear()

