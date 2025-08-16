# def generateTable(n):
#     table = ""
#     for i in range(1,11):
#       table += f"{n} X {i} = {n*i}\n"

# with open(f"tables/table_{n}.txt" , "w") as f:
#     f.write(table)


# for i in range(2,21):
#     generateTable(i)


import os

def generateTable(n):
    # Create 'tables' folder in the same location as this script
    folder_path = os.path.join(os.path.dirname(__file__), "tables")
    os.makedirs(folder_path, exist_ok=True)

    # Prepare multiplication table text
    table = ""
    for i in range(1, 11):
        table += f"{n} X {i} = {n * i}\n"

    # Write the file inside the 'tables' folder
    file_path = os.path.join(folder_path, f"table_{n}.txt")
    with open(file_path, "w") as f:
        f.write(table)

# Generate tables for numbers 2 to 20
for i in range(2, 21):
    generateTable(i)

print("Tables generated successfully inside the 'tables' folder.")
