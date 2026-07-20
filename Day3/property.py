class student:
    def __init__(self,name,age):
        self._name=name
        self._age=age

    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self,age):
        if age<0:
            print("Age cannot be negative")
        else:
            self._age=age

s1=student("Naveen",20)
print(s1.age)
s1.age=25
print(s1.age)
s1.age=-5   
print(s1.age)
