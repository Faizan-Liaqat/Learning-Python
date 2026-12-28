class Person:
    # def __init__(self, name, age, hobby, gender, father_name, mother_name, friend_name, teacher_name, favourite_subject):
    #     name= name 
    #     age= age
    #     hobby= hobby
    #     gender= gender 
    #     father_name= father_name
    #     mother_name= mother_name
    #     friend_name= friend_name
    #     teacher_name= teacher_name
    #     favourite_subject= favourite_subject

    name= "Alex Example"
    age= 25
    hobby= "reading"
    gender= "not specified"
    father_name= "Parent One"
    mother_name= "Parent Two"
    friend_name= "Friend Example"
    teacher_name= "Teacher Example"
    favourite_subject= "computer science"


    def info (self):
        print(f"""
              My name is {self.name}.
              I'm {self.age} currently.
              My hobby is {self.hobby}.
              I am {self.gender}.
              My father is {self.father_name}.
              My mother is {self.mother_name}.
              My best friend of life is {self.friend_name}.
              My teacher is {self.teacher_name}.
              My favourite subject is {self.favourite_subject}.
              """)


    
f=Person()
f.info()