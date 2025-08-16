a = int(input("Enter Number a : "))
b= int(input("Enter Number b : "))
c = int(input("Enter Number c : "))

def greatNumber(a , b, c):
    if( a> b and a>c):
        return a
    elif(b>c and b>a):
        return b
    elif(c>b and c>a):
        return c
    


print( f"This is the greast Number   {greatNumber(a ,b , c)}" )



    
    