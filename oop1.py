# 4 pillars of oop 
#1.abstraction
#2.encapsulation
#3.inheritance
#4.polymorphism

#eg for encapsulation
class ATM:
    def __init__ (self,balance):
     self.balance=balance
        
dbi=ATM(1000)
print(dbi.balance)       


#combining both abstraction and encapsulation
class Database:
    def __init__(self):
        #self.storage={} #public
       #self._storage={} #protected
        #self.__storage={}  #private 
        
    def write(self,key,value):
        self.__storage[key]=value
       
    def read(self,key):
        if key in self.__storage:
            print(self.__storage[key])
        else:
            print("DB item is not available")
                         
db=Database()
db.write("age",19)
db.write("name","deekshitha")      
db.read("name")        