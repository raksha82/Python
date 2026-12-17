import os, sys
file_name = input("Enter file name: ")
if os.path.isfile(file_name):
    print("File exists")
    f = open(file_name,"r")
else:
    print("File does not exist")
