friends = ["Apple" , "Orange" , 5,345.06, False, "Akash", "Rohan"]

print(friends)  # Apple

friends.append("Harry")  #  it is used to the add the end of the list   , it is muttable  

print(friends)  
# ['Apple', 'Orange', 5, 345.06, False, 'Akash', 'Rohan']
# ['Apple', 'Orange', 5, 345.06, False, 'Akash', 'Rohan', 'Harry']

#########


l1 =[1,34,62,2,6,11]    #  in this list count length 6  not index 
l1.sort()
print(l1)     #  sort the Ascending order  [1, 2, 6, 11, 34, 62]


l1.reverse()  #  [62, 34, 11, 6, 2, 1]  reverse print
print(l1)

#############


l2 = [1,25,48,78,26,40,]
print( len(l2))            # length 6 
l2.insert( 3 , 265)      # is is used to  the add for the any where data using list lingth

print(l2)  # [1, 25, 48, 265, 78, 26, 40]

 ########

l3 = [1,25,48,78,26,40,]
print(l3.pop(2))
print(l3)     #  [1, 25, 265, 78, 26, 40] it can be used to the  remove value

##########

l4 = [1,20,40,70,26,40]

print(l4.remove(2))
print(l4)