n = int(input("Enter Number : "))

for i in range(2,n):
    if(n%i)==0:
        print("Number is not prime")
        break                         # if not use this then bothe are print 

else:
    print("Number is Prime")

#     Enter Number : 3
# Number is Prime


# Enter Number : 4
# Number is not prime

