# walrus operator
'''
the walrus operator ( := )  introduced 3,8 allows you to assign values to variables as part of an expression  is offfically called assignment expression



'''

if (n := len([1,2,3,4,5])) > 3:
    print(f"List is too long ({n} elements, expected <=3 )" )
    
   # List is too long (5 elements, expected <=3 )