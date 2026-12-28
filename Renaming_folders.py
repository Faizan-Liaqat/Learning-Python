from os import *

print('''
Welcome!
    I am glade to help you in making folders.
    ''')

try:
    p=input("\nEnter the path:")
    n=input("\nEnter the CURRENT names of files (saperated by ','):")
    f=input("\nEnter the NEW names of files (saperated by ','):")
    
    chdir(p)
    file=n.split(",")
    nfile=f.split(",")
    
    for i in range (len(file)):
        rename(file[i] ,nfile[i])
    
    print("\nYour folders have renamed.\n")

except:
    print("\nSorry! some error occured.\nYou might check your path.\n\tOR \n Check current name of folder.\n")