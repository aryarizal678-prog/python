#square = lambda x : x * x
#print(square(5))

#x=10
#def demo ():
  ##  x=5
  #  print("inside",x)
#print("outside",x)
#demo()
#print(x)

#class User:
   # def __init__(self,name):
      #  self.name=name
  #  def display(self):
      #  print(self.name)    
#u1= User("Arya") 
#u1.display()

class Car:
    def __int__(self,brand,model,year):
        self.brand=brand
        self.model=model
        self.year=year
    def display(self):
        print(self.brand,self.model,self.year)
        
    def age(self,currentyear):
        return currentyear-self.year 
c1= Car("a","b",2020)
c1.age()
class Animal:
    def __init__(self,name):
        self.name=name
    def __str__(self):
        return f"animal str is {self.name}"
    def __repr__(self):
        return f"This class gives me the name of the animal name "
A1= Animal ("dog")




