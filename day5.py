#class animal:
  #  def speak(speak):
      #  print("animal speaks")

#class dog(animal):
    #def speak(self):
       # print("dog barks")

#d1=dog()
#d1.speak()

#class dog:
 #   def speak(self):
  #      print("bark")

#class cat:
 #   def speak(self):
  #      print("speak")

#class number:
 #  def __init__(self,value):
  #     self.value=value
   #def __add__(self,other):
    #   return number(self.value+other.value)    
   #def __str__(self):
    #   return str(self.value)
#n1=number(10)
#n2=number(20)
#print(n1)
#print(n1+n2)

#class distance:
 #   def __init__(self,feet,inches):
  #      self.feet=feet
   #     self.inches=inches
    #def __add__(self,other):

#with open("test.txt","r")as f:
 #   content=f.read()
  #  print(content)

#with open("test.txt","a")as f:
 #   f.write("hello,python!\n")

#import json
#data={
 #   "name":"arya",
  #  "role":"student"

#}
#with open("user.json","w")as f:
 #   json.dump(data,f,indent=4)

#import json

#with open("user.json","r")as f:
 #   data=json.load(f)
  #  print(data["name"])
   # print(data)

#import json
#data={
 #   "name":"hero",
  #  "level":3,
   # "score":"1500"
#}
#with open("progress.json","w")as f:
 #   data=json.load(f)
  #  print(data)

#try:
 #   x=int(input("enter a number:"))
  #  print(10/x)
#except ValueError:
 #   print("invalid input")
#except ZeroDivisionError:
 #   print("cannot divide by zero")

#try:
 #   f=open("data.txt")
#except FileNotFoundError:
 #   print("File not found")
#else:
 #   print(f.read())
#finally:
 #   print("Execution finished")

username_register = input("Enter your username to register: ")
password_register= input("Enter your password to register: ")
if len(password_register) <= 5:
    print("your password is weak")
else:
    print("your password is strong")

import getpass    
users={"username":"arya","password":"arya123"}
username_input=input("Enter your username to login:")
password_input=getpass.getpass("Enter your password to login:")
if users["username"]==username_input and users["password"]==password_input:
            print("login successful")
else:
 print("login failed")






