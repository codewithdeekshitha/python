#Inheritance

class user:
    def __init__(self,username):
        self.username = username
        
    def login(self):
        print(f"{self.username} logged in successfully")
        
class Admin(user):
    def delete_user(self):
        print("admin deleted the user")
        
a=Admin("deekshi")
a.login()
a.delete_user()

#super = calling parent class

class Family:
    def __init__(self, surname):
        self.surname = surname

class Child(Family):
    def __init__(self, surname, name):
        super().__init__(surname) #super=family
        self.name = name

child = Child("Gowda", "Ajay")
print(f"{child.name} {child.surname}")  # Inherits surname from Family     

#polymorphism

class Animal:
    def make_sound(self):
        pass

class Dog(Animal):
    def make_sound(self):
        print("Bark")

class Cat(Animal):
    def make_sound(self):
        print("Meow")

animals = [Dog(), Cat()]
for animal in animals:
    animal.make_sound()
    
                 