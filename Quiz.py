with open ("practice.txt", 'w') as f:
    f.write("""Hi Everyone
We are learning File I/O
using Java.
I like programming in Java.""")


def replacement(src='Java' , dest='Python'):
    with open("practice.txt",'r') as f:
        data=f.read()
        data=data.replace(src,dest)
        with open("practice.txt",'w') as f:
            f.write(data)
replacement()

with open ("practice.txt",'r') as f:
    data=f.read()
    if 'learning' in data:
        print("Learning exist in file.") 
    else:
        print("Learning doesn't exist in file.") 