def check(s):
    if "name" not in s or "marks" not in s:
        return None
    return "Valid"

def validate_marks(m):
    if(m>100):
        return 100
    if(m<0):
        return 0
    return m

def grade(m):
    if(m>=90):
        return "A"
    elif(m>=75):
        return "B"
    elif(m>=50):
        return "C"
    else:
        return "F"

def check_grade(m):
    
    x=grade(m)
    if(x=="F"):
        return "Fail"
    else:
        return "Pass"

def process_students( students ):
    result = ""
    for s in students:
        if not check(s):
            continue
        m=s["marks"]
        m=validate_marks(m)
        result = check_grade(m)
    
    return result

print(process_students([{"name": "naveen", "marks": 30}]))

