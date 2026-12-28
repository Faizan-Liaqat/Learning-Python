from os import *

print('''
Welcome!
    I am glade to help you in making folders.
''')

try:
    p=input("\nEnter the path:")
    f=int(input("\nEnter the number of folders:"))
    n=input("\nEnter the name of folder:")

    chdir(p)
    
    i=1
    while i<=f:
        mkdir(f"{n}({i})")
        i+=1

    print("\nYour folders have created.")
        
except:
    print("\nSorry! some error occured.\nYou might check your path.")