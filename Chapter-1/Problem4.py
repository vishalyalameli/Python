import os

path = r'E:\Python_New'  # change to your directory path
try:
    entries = os.listdir(path)
    print(f"Contents of {path}:")
    for name in entries:
        print(name)
except FileNotFoundError:
    print(f"Error: Directory {path} does not exist")
except PermissionError:
    print(f"Error: Permission denied for accessing {path}")

# it is used to the all system file path shoe depends on provide your path

