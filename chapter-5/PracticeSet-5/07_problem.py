# The values entered later will be  updeted

s= { 8,7,12,"Harry" , [1,2]}

s[4][0] = 9

# Python sets can only contain hashable (immutable) elements.

# A list like [1, 2] is mutable and unhashable



# Splution : 

#    If you want a set containing something like [1, 2]
# You must use an immutable type, such as a tuple:

# python
# Copy
# Edit
# s = {8, 7, 12, "Harry", (1, 2)}



# oblem.py
# Traceback (most recent call last):
#   File "e:\Python_New\chapter-5\PracticeSet-5\07_problem.py", line 3, in <module>
#     s= { 8,7,12,"Harry" , [1,2]}
#        ^^^^^^^^^^^^^^^^^^^^^^^^^
# TypeError: unhashable type: 'list'