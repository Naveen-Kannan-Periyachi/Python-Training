students = []


def register_student(name, age):

    if age < 18:
        return "Not Eligible"

    student = {
        "name": name,
        "age": age
    }

    students.append(student)

    print("Student Registered")

    return student