p1 = "Make a lot of money"
p2= "buy now"
p3 = "subscribe this"
p4 = "click this"

message = input("Enter your comment:")

if((p1 in message) or (p2 in message) or ( p3 in message) or (p4 in message)):
    print("This comment is a spam")

else:
    print("This  comment is not spam")


#     Enter your comment:click this button
# This comment is a spam

# Enter your comment:hi apply    when not match this comment 
# This  comment is not spam