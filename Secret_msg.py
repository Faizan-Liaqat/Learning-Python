from alphabets import *

print("""
    \nHey!
    Want to send secret message.
                OR
    Do you receive coded message.
    I can help you.
    """)


dec=int(input("\nDecide whether you wan't code(1) or decode(2):"))


if dec==1 :
    inp=input('\nEnter the sentence you want to code:')
    msg=inp.split()

    for items in msg:
    
        try:
            if len(items)==1:
                coded1=items[0]+' '
                print(coded1,end='\t')

            elif len(items)==2:
                coded2=items[1]+items[0]
                print(coded2,end='\t')

            elif len(items)==3:
                coded3=a+b+c+k+items[0]+d+e+f+l+items[1]+g+h+i+j+items[2]+m+n+o+p
                print(coded3,end='\t')

            elif len(items)>3:
                coded4=q+r+s+t+items[0]+u+v+w+x+items[1]+E+F+y+z+items[2:]+A+B+C+D
                print(coded4,end='\t')
                print()

            else:
                raise ValueError
    
        except:
            print("sorry some error occured.")


elif dec==2:
    inp=input('\nEnter the coded sentence for process of decoding:')
    msg=inp.split()

    for items in msg:
        try:
            if len(items)==1:
                decoded1=inp[0]
                print(decoded1,end='\t')

            elif len(items)==2:
                decoded2=items[1]+items[0]
                print(decoded2,end='\t')

            elif len(items)==19:
                decoded3=items[4:19:5]
                print(decoded3,end='\t')

            elif len(items)>19:
                decoded4=items[4:14:5]+items[14:-4]
                print(decoded4,end='\t')
                print()
            
            else:
                raise ValueError
    
        except:
            print("sorry some error occured.")

else:
    raise ValueError('You must enter 1 or 2.')