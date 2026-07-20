from typing import Optional
from typing import dict

stu:dict[str,int]={}

def register_student(name:Optional[str],age:int|None):

    if age is None:
        return "Age is required"
    if name is None:
        return "Name is required"
    if age < 18:
        return "Not Eligible"
    stu[name]=age
    print("Student Registered")
    return stu

if __name__=="__main__":
    print(register_student("Naveen", 20))
    