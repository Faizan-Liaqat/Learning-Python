from shutil import *
from os import *

print('''\n
Welcome!
    I am glade to help you in removing folders.
''')

try:
    p=input("Enter the path to folder:")
    n=input("Enter the name of folder you wan't to remove:")

    chdir(p)
    rmtree(n)

    print("\nYour folder is removed.")

except:
    print("\nSorry! some error occured.\nYou might check your path.")