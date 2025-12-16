# Lable the program written in problem 4 with comments.
import os                      # 1. Import the os module

# 2. Ask user to enter a directory path
directory_path = '/'  # Specify the directory path here

# 3. Get the list of all files and folders in the given directory
items = os.listdir(directory_path)

# 5. Loop through the list and print each item
for item in items:
    print(item)                # 6. Print each file/folder name
