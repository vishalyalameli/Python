n= int(input("Enter the number:"))

product = 1

for i in range( 1, n + 1):
    product = product *i

print(f"The factorial of {n} is {product}")

# Enter the number:5
# The factorial of 5 is 120