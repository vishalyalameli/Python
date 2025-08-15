# def goodDay(name ,ending= "" , satrting = "" ):
#     print("Good Day " +  name)
#     print(ending)
#     print("Good Day " +  satrting)


# goodDay("Vishal")
# goodDay("Yash" , " Thank You")
# goodDay("Pawan" , " Thank  you")

'''
Good Day Vishal

Good Day
Good Day Yash
 Thank You
Good Day
Good Day Pawan
 Thank  you
Good Day
'''

def goodDay(name ,ending= "" , satrting = "" ):
    print("Good Day " +  name)
    print(ending)
    print("Good Day " +  satrting)
    return "ok"   #  function retuen value means a 



a= goodDay("Yash" , " Thank You")
print(a)

# Good Day Yash
#  Thank You
# Good Day
# ok