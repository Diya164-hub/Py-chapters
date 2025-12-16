""" Write a pythin program to print the contents of a 
directory using the os module. Search online for the functions
which does that."""

import os

directory_path = '/'  # Specify the directory path here

contents = os.listdir(directory_path)

for item in contents:
    print(item)