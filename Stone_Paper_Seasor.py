from random import *

print("""\n
    Welcome!
      Lets play stone paper scissor.
      To exit the game enter 0.
      """)

list1=[1 , 2 , 3]

while True:
    comp= choice(list1)
    user= input ("\nFor stone enter 1 , For paper enter 2 , For scissor enter 3 :")    
    try:
        if comp == 1:
            if user == "1":
                print("\nComputer : Stone")
                print("You : Stone")
                print("The match is TIE.\n")

            elif user == "2":
                print("\nComputer : Stone")
                print("You : Paper")
                print("You WON the match.\n")

            elif user == "3":
                print("\nComputer : Stone")
                print("You : Scissor")
                print("You LOST the match.\n")
            
            elif user == "0":
                print("\nOk! We'r done.\n Thanks for your time.\n")
                break

            else :
                print("\nSorry ! You must enter a number between 0-3.")


        elif comp == 2:
            if user == "1":
                print("\nComputer : Paper")
                print("You : Stone")
                print("You LOST the match.\n")

            elif user == "2":
                print("\nComputer : Paper")
                print("You : Paper")
                print("The match is TIE.\n")

            elif user == "3":
                print("\nComputer : Paper")
                print("You : Scissor")
                print("You WON the match.\n")
            
            elif user == "0":
                print("\nOk! We'r done.\n Thanks for your time.\n")
                break
            
            else :
                print("\nSorry ! You must enter a number between 0-3.")


        elif comp == 3:
            if user == "1":
                print("\nComputer : Scissor")
                print("You : Stone")
                print("You WON the match.\n")

            elif user == "2":
                print("\nComputer : Scissor")
                print("You : Paper")
                print("You LOST the match.\n")

            elif user == "3":
                print("\nComputer : Scissor")
                print("You : Scissor")
                print("The match is TIE.\n")
            
            elif user == "0":
                print("\nOk! We'r done.\n Thanks for your time.\n")
                break
            
            else :
                print("\nSorry ! You must enter a number between 0-3.")
            
            
    except:
        print("\nSorry ! You must enter a number between 0-3.")
        break
