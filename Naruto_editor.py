class bond:
    def dad(self , dad_clan , dad_name , dad_eye , dad_ninjutsu , dad_haircolor):
        self.dad_clan = dad_clan
        self.name= dad_name
        self.eye = dad_eye
        self.ninjutsu =  dad_ninjutsu
        self.dad_haircolor = dad_haircolor
    
    
    def mom(self ,mom_clan , mom_name ,mom_eye, mom_ninjutsu, mom_haircolor):
        self.dad_clan1 = mom_clan
        self.name1=mom_name
        self.eye1 =  mom_eye
        self.ninjutsu1 = mom_ninjutsu
        self.mom_haircolor1 = mom_haircolor
    
    
    def son(self ):
        dad_length= int(len(self.name)/2)
        mom_length= int(len(self.name1)/2)
        self.son_name = self.name[:dad_length]+self.name1[mom_length:]
        
        print(f"\nGender: Male\nClan: {self.dad_clan1}\nName: {self.son_name}\nEye: {self.eye1}\nNinjutsu: {self.ninjutsu1}\nHair: {self.mom_haircolor1}")
    
    
    def daughter(self ):
        dad_length= int(len(self.name)/2)
        mom_length= int(len(self.name1)/2)
        self.daughter_name = self.name1[:mom_length]+self.name[dad_length:]
        
        print(f"\nGender: Female\nClan: {self.dad_clan}\nName: {self.daughter_name}\nEye: {self.eye}\nNinjutsu: {self.ninjutsu}\nHair: {self.dad_haircolor}")


a=bond()

dad_clan = input("\nEnter Dad's clan: ")
dad_name = input("\nEnter Dad's name: ")
dad_eye = input("\nEnter Dad's eye: ")
dad_ninjutsu = input("\nEnter Dad's special ninjutsu: ")
dad_haircolor = input("\nEnter Dad's Hair color: ")

mom_clan = input("\nEnter Mom's clan: ")
mom_name = input("\nEnter Mom's name: ")
mom_eye = input("\nEnter Mom's eye: ")
mom_ninjutsu = input("\nEnter Mom's special ninjutsu: ")
mom_haircolor = input("\nEnter Mom's Hair color: ")

a.dad( dad_clan ,dad_name , dad_eye , dad_ninjutsu , dad_haircolor)
a.mom( mom_clan ,mom_name , mom_eye , mom_ninjutsu , mom_haircolor)

a.son()
a.daughter()

