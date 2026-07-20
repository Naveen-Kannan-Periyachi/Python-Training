class student:
    dept="AIDS"
    def __init__(self,name,rollno):
        self.name=name
        self.rollno=rollno

    def display(self):
        print("Name:",self.name)
        print("Rollno:",self.rollno)
        print("Dept:",student.dept)

s1=student("Naveen",117)
s1.display()