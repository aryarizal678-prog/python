class person:
    species = "Homo sapiens"

    def __init__(self,name,age):
        self.name=name
        self.age=age

        print("I am ", self.name)

    def speak(self,sentence):
        print(self.name,sentence)

#  p1=person("arya",19)
# p2=person("jenisha",19)
# p3=person("anu",19)

# p1.speak("I like mechanics")
# p.speak("i like python")

class student:
    def __init__(self,name,age,roll):
        self.name=name
        self.age=age
        self.roll=roll
    def study(self):
        print(self.species)
        print("iam studying")

s=student("arya",19,10)
s.study()
s.speak("I like py")

