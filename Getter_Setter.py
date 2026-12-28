clan=input("Which clan do you like :")
name=input(f"Which character do you like from {clan} clan:")


class Person:
    
    def __init__(self,name,clan):
        self.name=name
        self.clan=clan
        self.__anime="Sample Character"
        print(f"{self.name} belongs to {self.clan} clan in {self.__anime}.")

    @property
    def strength1(self):
        self.newstrength= "Pro"
        return self.newstrength
    
    @strength1.setter
    def strength2(self):
        self.finalstrength= "Legend"
        return self.finalstrength


f=Person(name,clan)
print(f'''
        {f.name} {f.clan} is {f.strength1} in {f._Person__anime} season 1.
        
        {f.name} {f.clan} was {f.strength2} in {f._Person__anime} shipudden.        
        ''')
