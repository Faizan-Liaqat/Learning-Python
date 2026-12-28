'''
# tuple
tup=(5,5,9,45)
print(type(tup),tup)

# tuple
tup=(5,)
print(type(tup),tup)

# list
tup=[5,5,9,45]
print(type(tup),tup)

# setp
tup={5,5,9,45}
print(type(tup),tup)

# int
tup=(5)
print(type(tup),tup)

tup= (10,9,8,7,6,5,4,3,2,1)
print(tup[0])
print(len(tup))
print(len(tup)-1)
print(tup[-1]) #len - negative index = answer
print(tup[2])
print(len (tup))
if 5.6 in tup:
    print("Yes 5.6 is present in tuple")

tup2=tup[0:9:2]
print(tup2)

names= ("Greatest","hello","amigo","Greatest","legend","amigo")
f=list(names)
f[1]="legend"
names=tuple(f)
print(names)

legend= len(names)
print(legend)

import time
timestamp= time.strftime('%H , %M , %S')
print(timestamp)
timestamp= time.strftime('%H')
print(timestamp)
timestamp= time.strftime('%M')
print(timestamp)
timestamp= time.strftime('%S')
print(timestamp)

# OLD ONE
introduction= "My name is {1} and I am {2} years old. I belong to {0}."
name="legend"
age= 15
country="Pakistan"

print(introduction.format(country , name , age))

# NEW ONE
name=input("Whats your name:")
age = input("Tell me your age (years):")
region= input("From where you belong:")

print(f"""Hey!
    My name is {name}.
    I am {age} old.
    I belong to {region}.""")

price= 15.28515
print( f"The price of 1 dozan TOMATOES is {price:.1f} dollars" )

print(f"{80-40*2}")

print(type(f"{80-40*2}"))

name="legend"
age="15 Years"

someone= "Tell me format of f-string ?"
ME= f'Like this : f"My name is {{name}} and I am {{age}} years old."'
print(ME)




# VERY VERY**100000  IMPORTANT FOR INTERVIEW. (doc string , pip 8) 

def percentage (a,b):  # doc string is not comment but type of string.
    """Divide a over b and give percentage."""
    perc=(a/b)*100

percentage (450,520)
print(percentage)

print(percentage.__doc__)

def percentage (a,b): 
    print(a,b)   # doc string always written under "def" line.    
    """Divide a over b and give percentage."""
    perc=(a/b)*100

percentage (450,520)
print(percentage)

print(percentage.__doc__)


# PEP 8 (Python Enhansment Proposal) is the document to make your python program READABLE , MAINTAINABLE. 

import this   #imports a poem "The Zen Of Python" written by "TIM PETER".






# factorial(9)=9*8*7*6*5*4*3*2*1     CAN MULTIPLY FROM NUM TO 1
# factorial (0) = 1                  0 HAS ONLY FACTORIAL 1

# EASY FORMULA:
n=8
# factorial (n) = n* factorial(n-1)   

def factorial (n):
    if (n== 1 or n==0) :
        return 1
    else:
        return n * factorial(n-1)

# HOW IT WORKS ;
# 5 * factorial (4)
# 5 * 4factorial (3)
# 5 * 4 * 3factorial (2)
# 5 * 4 * 3 * 2 factorial (1)
# 5 * 4 * 3 * 2 * 1 = factor

print(factorial(3))
print(3*2*1)

print(factorial(4))
print(4*3*2*1)

print(factorial(5))
print(5*4*3*2*1)

print(factorial(0))

print(factorial(1))

# QUICK QUIZ ; Fibonacci sequence
def fibonacci (n):     
    if n==0:
        return (0) 
    elif n== 1:
        return (1)
    else:
        return n + fibonacci (n - 1)
    
n= int (input ("Enter number for fibonacci sequence:"))
print(fibonacci(n))




s= {8,7,6,9,5,2,4,8,9,9,9,9,9,}   # DOESNT RUN ANYTHING WHICH IS REPEATED.
print(s)

f={"legend" , 198 , False , 5984.646}  # NO GARENTY OF MAINTAINED ORDER.
print(f)

legend= {}   #IT IS EMPTY DICTIONARY DUE TO SIMILARITY OF {}.
print(type(legend))

legend= set()  # IT IS EMPTY SET.
print(type(legend))

legend= { "legend" , "hello" , "Zeeshan" , "amigo", 19 , 984 , 5698 }
for value in legend:
    print(value)





# SET METHODS

f1= {5 ,9 ,4 ,5}
f2= {5,9,8,5,1,2,6,}
print(f1.union(f2))   # UNION merge(milana) the sets.
f1.update(f2)   # UPDATE ; f2 KO KHOLO OR f1 ME DALO BUT DONT REPEAT VALUES.
print(f1)

f= {5,4,9,8,4,7,6,2,}
a= {5,2,4,7,9,6,3,4}
print(f.intersection(a))   # INTERSECTION will print repeating values.
f.update(a)
print(f)


f1= {5 ,9 ,4 ,5}
f2= {5,9,8,5,1,2,6,}
f1.union(f2)   # UNION OR INTERSECTION WILL CHANGE BOTH OF VARIABLES.
print(f1)
print(f2)

f1.update(f2)   # UPDATE WILL CHANGE FIRST VARIABLE PLACED BEFORE update.
print(f1)
print(f2)

f={"legend",6,9,8,2,5}
a={"hello",5,5,5,6,5}
print(f.symmetric_difference(a))   # WILL PRINT NON REPEATING VALUES.



f={"legend",6,9,8,2,5}
a={"hello",5,5,5,6,5}
print(f.difference(a))   # WILL PRINT NON REPEATING VALUE FROM 1st SET.(f-a)

f={"legend",6,9,8,2,5}
a={"hello",5,5,5,6,5}
print(f.isdisjoint(a))  # CHECKS ; IF BOTH SETS CONTAIN NON REPEATING VALUES AND PRINT (True)

f={"legend",6,9,8,2,5}
a={"hello",5,5,5,6,5}
print(f.issuperset(a))  # CHECKS ; IF SET1 CONTAIN VALUE OF SET2 AND PRINT(True)

f={"legend",6,9,8,2,5}
a={"hello",5,5,5,6,5}
f.remove("legend")   # USED TO REMOVE VALUE. IT ALSO THROW ERROR IN CASE OF NOT AVAILABLE VALUE.
print(f)

f={"legend",6,9,8,2,5}
a={"hello",5,5,5,6,5}
f.discard("legend")   # USED TO REMOVE VALUE. IT DIDNT THROW ERROR IN CASE OF NOT AVAILABLE VALUE.
print(f)


f={"legend",6,9,8,2,5}
a={"hello",5,5,5,6,5}
f.pop()   # REMOVE RANDOM VALUE. IT TELLS WHICH VALUE IS POPED.
print(f)

f={"legend",6,9,8,2,5}
a={"hello",5,5,5,6,5}
del f   # DELETE THE WHOLE SET.


f={"legend",6,9,8,2,5}
a={"hello",5,5,5,6,5}
f.clear()  # MAKE THE SET EMPTY.
print(f)

dic={
    "Plan":"Maybe not TODAY , not TOMORROW , but one day HE WILL RICHEST PERSON OF PAKISTAN.",
    "more information":"Hard work is key for sucess.",
    "Goal":"Billionare",
    "Rival":"Shahjahan",
    "Friend":"HE IS ALONE.",
    "Weakness":"010101010..... NONE.....",
    9040133:"legend",
    9040129:"Shahjahan",
    9040130:"Hempbang"
}

print(dic)   #THIS WILL PRINT WHOLE DIC.

print(dic[9040129])   #THIS IS FOR PARTICULAR VALUE.IT ALSO THROW ERROR IN CASE OF FALSE CONDITION.

print(dic.get(9040129))   #THIS WILL NOT THROW ERROR IN CASE OF FALSE CONDITION.


print(dic.keys())

print(legend.items())

for keys in dic.keys():
    print(f"The values corresponding to \"{keys}\" is \"{dic[keys]}\".")




a= {
    529:651,
    65584:6516,
    698516:65198,
}

f={
    "name":"legend"
}

a.update(f)
print(a.keys())

a.clear()
print(a)

f.pop ("name")
print(f)

a.popitem()   #  REMOVE LAST VALUE.
print(a)

del a




for i in range (10):
    print(i)
    
else :
    print("SORRY There is no integar.")   #ELSE CONDITION WILL EXECUTE IF ABOVE LOOP SUCESSFULLY COMPLETED.

print()

for i in range (10):
    print(i)
    if i==8:
        break
else :
    print("SORRY There is no integar.")   #ELSE CONDITION WILL NOTBEXECUTE BECAUSE ABOVE LOOP IS NOT SUCESSFULLY COMPLETED.




f= input("Enter the number: ")
print(f"Multiplication table of {f} is :-")

try:         #IF ANY ERROR OCCUR "try" , "except" WILL IGNORE AND DIDN'T STOP THE WHOLE PROGRAM.
    for i in range (11):
        print(f"  {int(f)} X {i} = {int(f)*i} ")
except :
    print("Sorry ! some error occured.")    

print()

print("Program is ended.")


try:
    f=5,9,4,6
    a=input("Enter the number: ")
    print(f"{f} * {int(a)} = {f*(int(a))}")
except ValueError:                         # WE CAN HANDLE THE SPECIFIC ERROR.
    print("Value Error.")
except IndexError:                         # WE CAN USE MULTIPLE except COMMANDS.
    print("Index Error.")




try:
    legend=[0,1,2,3,4,5,6]
    a=int (input("Enter the index:"))
    print(legend[a])
except:
    print ("Sorry some error occured.")
finally:
    print("The program ended.")   


# WHY WE USE finally KEYWORD , WE CAN WRITE IT SIMPLY?

def function():
    try:
        legend=[0,1,2,3,4,5,6]
        a=int (input("Enter the index:"))
        print(legend[a])
        return 1
    except:
        print ("Sorry some error occured.")
        return 0
    finally:
        print("The program ended.")   
        
print(function)
# USE FINALLY KEYWORD IS MUST IN DEFINING FUNCTION.




f= input("Enter any word:")
try:
    if f=="quit":
        print("QUIZ IS COMPLETED.")
except:
    raise ValueError("Value Error occured.")    # raises HELPS YOU TO GIVE ERROR AND STOP THE PROGRAM.



# TURNERY OPERATOR / CONDITIONAL OPERATOR
# SYNTAX : (if-condition-block)  if (condition) else (else-condition-block)

m=int (input("\n Enter the marks:"))
print("Pass") if (m>80) else print("Fail")        # elif CAN'T BE USED.




# WALRUS OPERATOR (:=)
# WALRUS OPERATOR IS SHORTCUT METHOD FOR ASSIGNING  or CHANGING VALUE.

for items in (i:=[1 , 3, 5 ,7 , 9]):
    print(items)




# INTRODUCTION TO OOPS

class character:   # CLASS IS LIKE GROUP
    gender = "Male"     # gender IS CLASS VARIABLE USED FOR WHOLE CLASS.
    def introduction(self):  # def IS CHARACTERISTICS OF class
        self.name="Yagami Light"   # FIRST ARGUMENT (self) REFERS TO INSTANCE(VARIABLE TO WHICH WE ARE ASSIGNING THIS class).
        self.profession= "Kira"
        print (f"Name : {self.name}")
        print(f"Profession : {self.profession}")

f=character()
f.kills= "About all criminals in this world"
f.introduction()
print(f"Kills : {f.kills}")



# CONSTRUCTOR & USE OF METHODS IN OOPS

class Person:   # EMPTY ROUND BRACKETS ARE MUST TO USE METHOD & NOT MUST TO USE VARIABLE
    def __init__(self, name , profession , kills ): #__init__ (initialize) IS CONSTRUCTOR ENABLES US TO MAKE CHARACTER INSTANTLY.
        self.name= name
        self.profession= profession
        self.kills= kills
        
    def info(self):
        print(f"{self.name} is {self.profession} who kills the {self.kills}.")


f=Person("Yagami Light" , "Kira" , "criminals of whole world")       #THERE ARE 3 ARGUMENTS , self IS AUTOMATICALLY PASSED ,(f IN THIS CASE)
print(f.name)           # NOTICE THE BRACKETS IN LINE 429,430
f.info()                # WHEN USING FUNCTION / METHOD : BRACKET MUST  |  WHEN USING VARIABLE : NO BRACKET
                        # LINE 430 CAN BE WRITTEN AS
Person.info(f)          # THATS WHY PROGRAMMERS CONFUSE IN NO. OF ARGUMENTS GIVEN.



# DECORATORS IN OOPS
class Employee():
    company="Legends Legecy" 

    def greetings(fx):    #greetings IS A METHOD AND WE ARE USING THIS AS DECORATOR
        def mfx(*args, **kwargs):   # *args, **kwargs ARE USED TO TAKE AUGUMENTS IN FUNCTION AS DICTIONARY & TUPLE RESPECTIVELY.
            print(f"\nWelcome to {Employee.company}.")
            fx(*args, **kwargs)
            print(f"Have a nice day.\n")
        return mfx

    @greetings    # @ INDICATES THAT greetings METHOD IS BEING USING HERE.
    def __init__(self , name , post):
        self.name=name
        self.post = post
        print(f"So, you'r {self.name}, a {self.post} huh. \nOk! Your goals are in you caben.\nGo and check.")

f=Employee("legend" , "Developer")


# ----------------------------------(INHERITANCE)-----------------------------------
# PUTTING ONE CLASS INTO ANOTHER IS CALLED INHERITANCE



# SINGLE INHERITANCE
# IT CONTAIN 1 PARENT CLASS AND 1 CHILD CLASS (word parent and child isn't specific)

class parents():
    father_occupation = "Army Force"
    mother_occupation = "Doctor"

class child(parents):
    def __call__(self):
        self.father= super().father_occupation
        self.mother= super().mother_occupation
        self.d= self.father.split(" ")
        self.id= self.mother.split(" ")
        self.kid= self.d+self.id
        print(f"Kid of {self.father} and {self.mother} will be {self.kid[0] +self.kid [-1]}.")

legend=child()
legend()



# MULTIPLE INHERITANCE
# IT CONTAINS 1 CHILD CLASS AND 1 OR MORE PARENT CLASS

class Mom:  
    name1= "Sakura" 
    eye1 =  "Normal"
    ninjutsu1 = "Sage Mode"


class Dad:
    name= "Sasuke"
    ninjutsu =  "Susanu"
    eye ="Sharingun" 


class Son(Mom , Dad):       # SON CLASS HAVE ALL ABILITIES FROM DAD AND MOM CLASS
    na=Dad.name+Mom.name1
    n=list(na)
    f=int(len(Dad.name)/2)
    a=int(len(Mom.name1)/2)
    an= n[: a]
    fn= n[-f :]
    name2 =fn,an
    
    def info(self):
        print(f"\nTheir son name will be",end=" ")
        for items in self.fn:
            print(items,end=" ")
        
        for items in self.an:
            print(items,end=" ")
        print(f" having {Mom.eye1} eyes and she will {Dad.ninjutsu} master.\n")


class Daughter(Mom , Dad):     # DAUGHTER CLASS HAVE ALL ABILITIES FROM DAD AND MOM CLASS
    na=Dad.name+Mom.name1
    n=list(na)
    f=int(len(Dad.name)/2)
    a=int(len(Mom.name1)/2)
    an= n[: a]
    fn= n[-f :]
    name3 =an,fn
    
    def info(self):
        print(f"\nTheir daughter name will be",end=" ")
        for items in self.an:
            print(items,end=" ")
        
        for items in self.fn:
            print(items,end=" ")
        print(f" having {Mom.eye1} eyes and she will {Dad.ninjutsu} master.\n")


son=Son()
son.info()

d=Daughter()
d.info()






# MULTILEVEL INHERITANCE
# IT CONTAINS CHILD CLASS , PARENT CLASS AS WELL AS GRAND PARENT CLASS  . ITS STRUCTURE IS LIKE BRANCHES OF TREES.

grand_dad_name= input("\nEnter the Grand Dad's name:")
grand_dad_strength= input("\nEnter the Grand Dad's special power:")
grand_mom_name= input("\nEnter the Grand Mom's name:")
grand_mom_strength= input("\nEnter the Grand Mom's special power:")
mom_name= input("\nEnter the Mom's name:")
mom_strength= input("\nEnter the Mom's special power:")

class grand_parent():
    grand_dad_strength= grand_dad_strength
    grand_dad_name= grand_dad_name
    grand_mom_strength= grand_mom_strength
    grand_mom_name= grand_mom_name

class parent(grand_parent):
    dad_name= grand_parent.grand_dad_name[0:3]+grand_parent.grand_mom_name[-3:]
    dad_strength= grand_parent.grand_dad_strength+ grand_parent. grand_mom_strength
    mom_strength= mom_strength
    mom_name= mom_name
    kid= f"the character having {grand_parent.grand_dad_name}'s {grand_parent.grand_dad_strength} and {grand_parent.grand_mom_name}'s {grand_parent.grand_mom_strength}. "
    print(f"\nChild of {grand_parent.grand_dad_name} and {grand_parent.grand_mom_name} will be {kid}. ")

class child(parent):
    def __init__(self ):
        self.child= f"the character having {parent.dad_name}'s {parent.dad_strength} and {parent.mom_name}'s {parent.mom_name}. "
        print(f"\nChild of {parent.dad_name} and {parent.mom_name} will be {self.kid}. ")

gp= grand_parent()
p = parent()
c = child()




# GETTERS AND SETTERS + PRIVATE VARIABLE

clan ='Uchiha'
name='Sasuke'

class Person:
    
    def __init__(self,name,clan):
        self.name=name
        self.clan=clan
        self.__anime="Sample Character"       # __variable REFERS TO PRIVATE VARIABLE & CANNOT BE ACCESSED EASILY
        print(f"{self.name} belongs to {self.clan} clan in {self.__anime}.")

    @property                       # @property IS GETTER IN THIS CASE
    def strength1(self):
        self.newstrength= "Pro"
        return self.newstrength
    
    @strength1.setter               # SETTER IS USE TO SET GETTER BY "@getter_method_name.setter"
    def strength2(self):
        self.finalstrength= "Legend"
        return self.finalstrength


f=Person(name,clan)
print(f"""
        {f.name} {f.clan} is {f.strength1} in {f._Person__anime} season 1.      # PRIVATE VARIABLE CAN BE ACCESSED BY '_class__variable'.
        
        {f.name} {f.clan} was {f.strength2} in {f._Person__anime} shipudden.        
        """)


_________________________________(RANDOM MODULE)________________________________________

from random import*

a=randint(0,2)     # RETURN RANDOM NUMBER BETWEEN GIVEN RANGE
print(a)

b=[3,3,9]
ba=choice(b)       # RETURN RANDOM ITEM FROM GIVEN SEQUENCE
print(ba)

c=random()         # RETURN RANDOM FLOAT FROM 0-9
print(c)




# STATIC METHOD AND CLASS METHOD

class employee:
    
    def __init__(self , name , age):
        self.name=name
        self.age=age
        print(f"Name : {self.name} , Age : {self.age} ")
        
    def company(self):
        self.company="Apple"
        print( self.company )
    
    @classmethod                    # @classmethod ALLOW US TO TAKE 1 ARGUMENT AS CLASS INSTEAD OF INSTANCE(self).
    def company11(cls,company):      
        cls.company1=company
        print( cls.company1)

    @staticmethod                   # @staticmethod ALLOW US NOT TO USE INSTANCE VARIABLE. 
    def add(a,b):                   # INSTANCE VARIABLE (self) IS NOT MUST IN STATICMETHOD.
        return a+b


f=employee("legend" , 15 )
f.company()
f.company11("Tesela")
f.add(2 , 9)                        # STATICMETHOD CAN BE ACCESSED BY USING INSTANCE VARIABLE (f in this case) OR CLASS NAME (employee in this class)
employee.add(9,3)



# help , __dir__ AND dict METHOD

# help , __dir__ AND dict METHODS ARE USED WHEN WE ARE DEALING WITH STRANGE MODULE OR CLASS THAT IS BEING IMPORTED FROM SOME OTHER SOURCE
class employee:
    def __init__(self , name , qualification ):
        self.name=name
        self.oc=qualification
    
    def intro(self):
        print(f"So you are {self.name} and occupation ....{self.oc} right.")

# WE USE dir METHOD IF WE DOESN'T KNOW THE METHODS IN CLASS OR ANY MODULE.
f=employee("legend" , "CEO of Legends Legecy")
print(dir(f))        # GIVES THE METHODS AS A LIST.

# print(help(f))       #  HELPS BY GIVING US INFORMATION ABOUT MODULE OR CLASS (enter in terminal for more information)

print(f.__dict__)      #  GIVES THE METHODS AND INFORMATION AS DICTIONARY (try to understand more).










# MAGIC/ DUNDER METHOD
# NOTICE THAT IN dir() RESULT ,YOU WILL SEE METHODS LIKE __METHOD__
# THESE ARE CALLED DUNDER METHOD / MAGIC METHOD EXCEPT __init__ (which is constructor)



# __str__     
class employee:
    def __init__(self , name , qualification ):
        self.name=name
        self.oc=qualification
    
    def __str__(self):          # HERE WE ARE USING __str__.
        return f"So you are {self.name} and occupation ....{self.oc} right."     # return IS MUST . print IS NOT ALLOWED.

f=employee("legend" , "CEO of Legends Legecy")
print(str(f))                   # HERE WE ARE USING str.      THAT'S WHY WE SAY THIS MAGIC METHOD       WE CAN'T MAKE MAGIC METHOD OF OUR OWN CHOICE.




# __repr__
class employee:
    def __init__(self , name , qualification ):
        self.name=name
        self.oc=qualification
    
    def __repr__(self):      # repr IS USED AS RESERVED str        MEANS IF INTERPRETER CAN'T FOUND __str__ IT WILL AUTOMATICALLY TRANSFER CONTROL TO __repr__
        return f"So you are {self.name} and occupation ....{self.oc} right."

f=employee("legend" , "CEO of Legends Legecy")
print(f)                    # HERE WE ARE NOT USING ANY METHOD.      CUZ NO __str__ IS PRESENT SO, __repr__ IS BEING USED AS INTRODUCTION \ GREETING     




# __len__
class employee:
    def __init__(self , name , qualification ):
        self.name=name
        self.oc=qualification
    
    def __len__(self):      # __len__ IS A METHOD THAT RETURNS THE LEN OF NAME       
        i=len(self.name)
        return i

f=employee("legend" , "CEO of Legends Legecy")
print(len(f))                   # HERE WE ARE USING LEN OF OBJECT BUT IT TELLS US LEN OF NAME CUZ OF UPPER __len__ METHOD      
                                # DIRECT USE OF LEN WITHOUT __len__ THROW ERROR CUZ IT REFERS TO OBJECT.



# __call__
class employee:
    def __init__(self , name , qualification ):
        self.name=name
        self.oc=qualification
    
    def __call__(self):      # __call__ IS A METHOD THAT RETURNS ITS INTENT WHEN WE CALL THE OBJECT EVEN IF WE print OR NOT      
        return f"Hey! I am {self.name} , the {self.oc}."

f=employee("legend" , "CEO of Legends Legecy")
f()                 # HERE WE ARE USING f(), WE DIDN'T print IT.     SEEMS LIKE WE CALL HIM AND HE\SHE RESPOND US.       IT DOESN'T THROW ERROR object is not call able.







# SUPER KEYWORD

class dad():
    def __init__(self , name):
        self.name= name

class child(dad):
    def __init__(self,name):
        super().__init__(name)                      # HERE WE ARE USING CONSTRUCTOR OF dad CLASS
        print (f" I am child of {self.name}")       # ENABLE US TO ACCESS METHODS OR VARIABLES FROM PARENT CLASS.

f=child("legend")




# METHOD OVER RIDING

class square:
    def __init__(self,l,l1):
        self.l=l
        self.l1=l1
    
    def area(self):
        return self.l*self.l1
    
    def perimeter(self):
        return 2*(self.l+self.l1)

class cube(square):
    def __init__(self,l1,l2,l3):
        super().__init__(l1,l2)                 # THIS STEP IS MUST TO INHERIT METHOD FROM OTHER CLASS
        self.l3 = l3
    
    def cube1(self):
        return  super().area() * self.l3        # WE CAN ALSO USE super() TO USE METHOD FROM OTHER CLASS

c=cube(5,5,5)
print(c.cube1())



# pip > freeze MAKE FREEZE FILE FOR HELP ABOUT PIP







# __________________________________(PyPDF2 Module)______________________________________


# BASE OF EACH PROGRAM
from PyPDF2 import PdfFileReader,PdfFileWriter
with open ('a.pdf','rb' ) as f:                     # OPENING IN BINARY MODE IS MUST BECAUSE PDF ALWAYS EXIST IN BINARY MODE.
    writer=PdfFileWriter()                          # POINT OF INTEREST: () IS EMPTY , WE WILL ADD PAGES SOON.
    reader= PdfFileReader(f)


# GETTING METADATA.
    information= reader.getDocumentInfo()         # USED TO GET METADATA (AUTHOR , DATE , PUBLISHER etc.)ABOUT PDF
    print(information)


# GETTING NUMBER OF PAGES
    print(reader.getNumPages())                   # USED TO GET NUMBER OF PAGES (int)


# GETTING DATA FROM SPECIFIC PAGE
    page=reader.getPage(0)                        # USED TO GET ENCODED INFORMATION FROM INDEX OF PAGES.
    print(page.extractText())                     # USED TO GET DECODED INFORMATION FROM THAT PAGE.



# ROTATING PAGES AND SAVING IT
    page=reader.getPage(3)                        # USED TO SELECT PAGE.
    page.rotate_clockwise(180)                    # ROTATES CLOCKWISE AS SPECIFIC DEGREE (180 in this case)
    writer.addPage(page)                          # ADDS THE PAGE IN writer OBJECT.
    
    with open ("New File.pdf","ab")as a:          # WE NEED TO MAKE NEW FILE TO SAVE CHANGES.
                writer       .    write(a)        # MEANS PdfFileWriter KE ANDR KA CONTENT a MEIN WRITE KRO.
    # NORMALLY :
    #               NEW_FILE    .    NEW_CONTENT 
    # IN THIS CASE:
    #               NEW_CONTENT .    NEW_FILE                 # THIS IS DUE TO PDF FILE.


# MERGING OF FILES.
    files= ["a.pdf","New File.pdf"]                         # MAKE LIST OF FILES TO BE ACCESSED.
    for items in files:
        pdf_reader= PdfFileReader(items)                    # IT READS FILE FROM LIST ONE BY ONE.
        for i in range (pdf_reader.getNumPages()):
            Page=pdf_reader.getPage(i)                      # THEN READ PAGE OF THAT
            writer.addPage(Page)                            # THEN ADD PAGES TO writer OBJECT
    
    with open ("Latest File.pdf","wb") as nf:               # MAKE NEW FILES CONTAINING ALL FILES FROM LIST
        writer.write(nf)


# ACCESSING SPECIFIC PAGE.
    PAGE= reader.getPage(5)
    writer.addPage(PAGE)
    with open ("New_File.pdf",'wb') as a:
        writer.write(a)


# ACCESSING EACH PAGE SEPARETLY AND SAVING IT.
    for i in range(reader.getNumPages()):
        write= PdfFileWriter()                                 # WITHOUT THIS , YOUR 2nd , 3rd , 4th WILL CONTAIN ALL PREVIOUS PAGES.
        pg= reader.getPage(i)
        write.addPage(pg)
        with open(F"Page ({i+1}).pdf", "wb") as g:
            write.write(g)


# ADDING WATERMARK
    Read= PdfFileReader("New_File.pdf" , "rb")                   # READ THE FILE HAVING WATERMARK
    watermark= Read.getPage(0)                                   # zamzar.com HELPS US TO CNVERT PNG FILE TO PDF.
    
    reader = PdfFileReader("a.pdf", "rb")
    writer = PdfFileWriter()
    for i in range(reader.getNumPages()):
        pdf= reader.getPage(i)
        pdf.mergePage(watermark)                                 # ADD WATERMARK TO EACH PAGE
        writer.addPage(pdf)
    
    with open ("Merged file.pdf" , "wb") as j:
        writer.write(j)


# PUTTING PASSWORD
    # THIS METHOD CAN PROTECT YOUR FILE FROM NOOB COMPUTER USER NOT FOR EXPERTS
    for i in range(reader.getNumPages()):
        pages= reader.getPage(i)
        writer.addPage(pages)
    
    # encrypt METHOD TAKES 3 ARGUMENTS (user_password , owner_password , use_128bit)  
    writer.encrypt(user_password="legend@123" , owner_password=None , use_128bit=True )      # INTEGER IS NOT ALLOWED IN user_password.
    # ALWAYS TRY TO (owner_password= None , use_128bit= True)
    with open ("LATEST FILES.pdf" , "wb") as k:
        writer.write(k)


# CONVERTING IMAGE TO PDF
from img2pdf import convert
img= "D:\Python Programs\YAGAMI LIGHT LAUGH.jpg"
with open ("image.pdf" , "wb") as legend:
    legend.write(convert(img))


# METHOD OVERLOADING
# CALLING METHOD WITH SHORTCUT TO INCREASE READABILITY IS CALLED METHOD OVERLOADING

class equation:
    def __init__(self, i, j, k):
        self.x = i
        self.y = j
        self.z = k
    
    def __str__(self):
        return f"{self.x}x + {self.y}y + {self.z}z"
    
    def __add__(self, m):
        return equation(self.x + m.x  ,  self.y+m.y  , self.z+m.z) 
v1 = equation(3, 5, 6)
print(v1)

v2 = equation(1, 2, 9)
print(v2)

print("-------------")
print(v1 + v2)                   # HERE + SIGN INCREASE READABILITY,
print("-------------")
print(type(v1 + v2))




# OVERLOADED NAME OF METHOD       METHOD NAME IN CLASS
#           +                :         __add__
#           -                :         __sub__
#           *                :         __mul__
#           /                :         __truediv__
#           <                :         __lt__
#           >                :         __gt__
#           ==               :         __eq__




# HYBRID INHERITANCE
# HYBRID MEANS COMBINATION . INHERITANCE IN WHICH TWO OR MORE DIFFERENT TYPES OF INHERITANCES ARE INCLUDE IS CALLES HYBRID INHERITANCE

class BaseClass:
    pass

class Derived1(BaseClass):                      # SINGLE INHERITANCE    |                                 |           
    pass                                                            #   |      MULTIPLE INHERITANCE       |          
                                                                    #   |                                 |              
class Derived2(BaseClass):                      # SINGLE INHERITANCE    |                                 |       HYBRID INHERITANCE                                                   
    pass                                                                                                # |
                                                                                                        # |
class Derived3(Derived1, Derived2):             # MULTILEVEL INHERITANCE                                  |             
    pass




# HIERARCHICAL INHERITANCE
# HIERARCHICAL INHERITANCE SHOWS US TREE LIKE STRUCTURE

class BaseClass:
    pass

class D1(BaseClass):
    pass

class D2(BaseClass):
    pass

class D3(D1):
    pass




# COMMAND LINE UTILITY
# HELPS UP TO OPERATE VARIOUS FUNCTIONS VIA COMMANDS.

# I WAN'T TO LEARN COMMAND LINE UTILITY IN FUTURE.
# HEY CEO OF LEGENDS LEGECY , TRY TO LEARN COMMAND LINE UTILITY







# ___________________________________________________(TIME)__________________________________________________________

from time import time , sleep , strftime , localtime

# time.time()
print(time())                                             # IN PYTHON, THE TIME() FUNCTION RETURNS THE NUMBER OF SECONDS PASSED SINCE EPOCH (THE POINT WHERE TIME BEGINS). FOR THE UNIX SYSTEM, JANUARY 1, 1970, 00:00:00 AT UTC IS EPOCH.

# time.localtime
local= localtime()                                        # time.localtime() CONSIST OF VARIABLE IN WHICH CURRENT SITUATIONS ARE ASSIGNED.
print(local)

# time.strftime
print(strftime("%d , %m  , %Y  |  %H :  %M  :  %S", localtime()))  # time.strftime() ENABLES US TO ACCESS time.localtime() VARIABLES BY THIS METHOD.
print(strftime("     %d      -      %m      -      %Y        %H      :      %M     :      %S", localtime()))
#                    date    -     month    -      year      hour    :     minutes :     seconds

# time.sleep()
time.sleep(9)                                             # SLEEPS THE PROCESS OF EXECUTION FOR LIMITED SECONDS (9 in this case)
# 






# _________________________________________________(SHUTIL)__________________________________________________________

from shutil import *

#         SOURCE            ,  DESTINATION 

copy ("New Programs\Main.py" , "New_Main.py")      # COPY THE FILE FROM SOURCE TO DESTINATION ALONG WITH NEW NAME .

copy2 ("New Programs\Main.py" , "New_Main.py")     # SAME AS shutil.copy() but shutil.copy2 ALSO COPY META DATA .

copytree('Backuped folders' , "new backup")        # COPY THE FOLDER ALONG WITH ALL SUB FOLDERS OR FILE .

move("legend" , "New Programs")                    # MOVE THE FILE FROM FILE TO DESTINATION .

#          DESTINATION
rmtree("new backup")                               # ONLY REMOVE FOLDER ALONG WITH SUB FOLDER OR FILE.


import os 
os .remove("New Programs\__pycache__")                          # os.remove IS USED TO REMOVE FILE OR EMPTY FOLDER.




# _______________________________________(WIN32COM.CLIENT)_____________________________________________

import win32com.client as f            # FIRST import win32com.client THAT HAVE WINDOW VOICE

text = input("Enter the text:")

step1= f.Dispatch("SAPI.SPvoice")      # Dispatch FUNCTION SPECIFY THE VOICE , WITHOUT SPECIFICATION OUR STATEMENT WILL NOT BE READED

step2= step1.speak(text)               # speak SPECIFY WHICH TEXT IS TO BE SPEECHED







# GENERATORS | yield KEYWORD
# yield KEYWORD IS LAZY AND GIVES US LIMITED AMOUNT OF VALUES.

def id():
    for i in range (1000):
        yield i                 # yield KEYWORD ALLOW US TO GAIN INSTANT ACCESS TO VALUE. 
                                # WHILE return STORES ALL THE VALUES.
ids= id()                       # SPECIFYING VARIABLE IS IMPORTANT CUZ WITHOUT IT , OUR next KEYWORD WILL HAVE THE SAME RESULT.
print(next (ids))    #    |                  
print(next (ids))    #    |                  
print(next (ids))    #    | next KEY WORD ALLOW US TO ACCESS VALUES ONE BY ONE AT A TIME.               
print(next (ids))    #    |                  
print(next (ids))    #    |                  

for items in id():
    print(items)

# ABOVE EXAMPLE HELPS US IN ASSIGNING ID TO SPECIFIC EMPLOYEE OF COMPANY.





# MAINTAINING CACHE / functools

from functools import lru_cache        # MUST FOR CACHING
from time import sleep

@ lru_cache(maxsize= None)             # MAINTAIN CACHE AND STORE IT TEMPORARY.
def a(value):
    sleep(3)
    return value * 5

print(a(1))
print(a(2))
print(a(3))
print(a(1))                            # TEMPORARY STORED VALUE WILL RUN FASTER.
print(a(2))



# __________________________________________(REGULAR EXPRESSION)__________________________________________

# []  Represent a character class
# ^   Matches the beginning
# $   Matches the end
# .   Matches any character except newline
# ?   Matches zero or one occurrence.
# |   Means OR (Matches with any of the characters separated by it).
# *   Any number of occurrences (including 0 occurrences)
# +   One or more occurrences
# {}  Indicate number of occurrences of a preceding RE to match.
# ()  Enclose a group of REs




import re 

txt= "Cyclone Dumazile was a strong tropical | cyclone in 0 the South-West 2018 Indian Ocean that affected Madagascar and Réunion in early March"

# COMMONLY USED ARE FOLLOWING:
#                  SOURCE      DESTINATION
find1= re.search(r"[A-Z]+yclone" , txt)            # [] MAKES THE CLASS (A-Z in this case)
print(find1)

find2= re.search(r"^Cyclone" , txt)                # ^ CHECKS THE FIRST LETTER OF FIRST WORD OF DESTINATION
print(find2)

find2= re.search(r".strong" , txt)                 # . MATCHES ANY CHARACTER EXCEPT CHARACTER IN NEW LINE
print(find2)

find2= re.search(r"D+yclone" , txt)                # + USED TO COMBINE EXPRESSION   
print(find2)





# ASYNCIO

import asyncio

async def legend_id():                 # async FUNCTION IS MUST TO PERFORM ASYNC OPERATIONS.
    await asyncio.sleep(1)             # await MEANS WAIT UNTIL COMPUTER IS BUSY BUT FREQUENT START WHEN YOU GOT LITTLE OPENING. 
    print("legend")
    return 1

async def hello_id():
    await asyncio.sleep(1)
    print("hello")
    return 1+1

async def zeeshan_id():
    await asyncio.sleep(1)
    print("Zeeshan")
    return 1+1+1

f= asyncio.gather(legend_id(),hello_id(),zeeshan_id())     # GATHER ALL FUNCTIONS TO RUN FREQUENTLY.
print(f)




# MULTI THREADING

import threading
from time import *
from concurrent.futures import ThreadPoolExecutor as f

def func(seconds):
    print(f"Sleeping for {seconds} seconds")
    sleep(seconds)
    return seconds

def main():
    time1 = perf_counter()                                             # time.perf_counter COUNTS THE PERFORMANCE.
    #                    Normal Code
    func(4) 
    func(2)
    func(1)
    final_time= perf_counter()-time1
    print(f"The final time after above calculation is {final_time}")
    
    
    #               Same code using Threads
    time2 = perf_counter()
    t1 = threading.Thread(target=func, args=[4])                        # ASSIGN THE THREAD TO SPECIFIC TASK
    t2 = threading.Thread(target=func, args=[2])
    t3 = threading.Thread(target=func, args=[1])
    t1.start()                                                          # TELL THE THREAD TO START WORING AND THROW ON BACKGROUND
    t2.start()
    t3.start()
    
    t1.join()                                                           # WAIT TILL PROCESSING OF FUNCTION ENDED (t1 in this case)
    t2.join()
    t3.join()
    #                    Calculating Time of second shift
    time3 = perf_counter()
    print(f"The final time of 2nd shift is {time3 - time2}")






# MULTI PROCESSING

import multiprocessing
import requests

def downloadFile(url, name):
    print(f"Started Downloading {name}")
    response = requests.get(url)
    open(f"files/file{name}.jpg", "wb").write(response.content)
    print(f"Finished Downloading {name}")



url = "https://picsum.photos/2000/3000"
pros = []
for i in range(50):
    p = multiprocessing.Process(target=downloadFile, args=[url, i])
    p.start()
    pros.append(p)

for p in pros:
    p.join()

'''