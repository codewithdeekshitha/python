#Create a Class with a Constructor:

#Write a class Movie with attributes title and rating using the __init__() constructor.
#Define a method to display the movie’s title and rating.

class movie:
    def __init__ (self,title,rating):
        self.title=title
        self.rating=rating
        
    def display(self):
       print(f"movie title :{self.title}")
       print(f"movie rating :{self.rating}")
            
doom =movie("doom",9)
doom.display()

#Create a class Employee with attributes name, designation, and salary (default value of salary is 30,000).
#Write a method that displays the details of each employee.
#Create multiple Employee objects with different values for name and #designation, and test the default salary behavior.

class employee:
    def __init__ (self,name,designation,salary=20000):
        self.name=name
        self.designation=designation
        self.salary=salary
    
    def display(self):
        print(f"""the detials of employee:
              name:{self.name},
              designation:{self.designation},
              salary={self.salary}""") 
        
deekshitha=employee("deekshitha","student",89000)
rashmi=employee("rashmi","student")
manya=employee("manya","student",764574)
deekshitha.display()
rashmi.display()
manya.display()