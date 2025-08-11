marks1 = int(input("Enter Number 1:"))
marks2 = int(input("Enter Number 2:"))
marks3 = int(input("Enter Number 3:"))
marks4 = int(input("Enter Number 4:"))

# Check for the total percentage

total_percentage = (100*(marks1 + marks2 + marks3 +marks4)) /400

if(total_percentage>=40):
    print("You are Pass :", total_percentage)

else:
    print(" You filed , try again next year ! : " , total_percentage)


# Enter Number 1:50
# Enter Number 2:78
# Enter Number 3:90
# Enter Number 4:80
# You are Pass : 74.5