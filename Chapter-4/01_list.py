#   list can be changes for the existing data  not create  new  list  but string not changes existing  it can be always changes new string create 
  # it is muttable means is changes
  # in python list inside the list is allowed
  # eg : marks = [["Harry" , 100] , ["vishal", 200], ] it is  very hey complex


#  python list is containers to store a set of values of any data type
# eg : friends = ["apple" , "akash", "rohan" ,7, false]
 # apple = str() , akash = can store value of any datatype ,7 = int() , false =  bool()

friends = ["Apple" , "Orange" , 5,345.06, False, "Akash", "Rohan"]

print(friends[0])  # Apple

friends[0] = "Grapes" 

print(friends[0])  # Grapes
print(friends[1:4])   #  ['Orange', 5, 345.06]
