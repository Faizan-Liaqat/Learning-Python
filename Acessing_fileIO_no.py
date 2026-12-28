with open("Mark_Sheet","w") as f:
    f.write("83,94,62\n")
    f.write("83,62,44\n")
    f.write("62,68,47\n")

with open("Mark_Sheet","r") as f:
    
    fa=f.read()
    a=fa.split()[0]
    b=fa.split()[1]
    c=fa.split()[2]

    aa=a.split(",")
    ba=b.split(",")
    ca=c.split(",")

    l=[aa,ba,ca]
    i=0
    
    while i<3:
        lk=l[i]
        print(f"\nMarks of student {i+1} in Physics is {lk[0]}.")
        print(f"Marks of student {i+1} in Chemistry is {lk[1]}.")
        print(f"Marks of student {i+1} in Mathematics is {lk[2]}.\n")
        i+=1
        