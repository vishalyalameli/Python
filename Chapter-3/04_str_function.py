#  len() it is function case sensitive

name = "Harry"
print(len(name))   # 5  it is return string length return


print(name.endswith("rry"))   # it is return  string endswith  , it is return true 

print(name.startswith("ha"))   # it is casesensitive , it is return false



#  capitalize()  : it is used only starting character capital only


a= "vishal"
print(a.capitalize())   #  Vishal


#  string.find()

s= "hello world"

index = s.find("world")
print(index)            # 6 it is used to the find the word  where use it  using index wise


# string replace()

z= "vishal"

replaced_string = z.replace("vishal", "vikas")
print(replaced_string)   # vikas  it is case sensitive all small letter and capital letter all are check

#  

 
