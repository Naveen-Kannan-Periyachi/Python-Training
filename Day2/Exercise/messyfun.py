def process_students(students):
    passed = 0
    failed = 0

    for s in students:
        if "name" not in s or "marks" not in s:
            print("Invalid student:", s)
            continue

        m = s["marks"]

        if m < 0:
            m = 0
        if m > 100:
            m = 100

        if m >= 90:
            grade = "A"
        elif m >= 75:
            grade = "B"
        elif m >= 50:
            grade = "C"
        else:
            grade = "F"

        if grade == "F":
            result = "Fail"
            failed += 1
        else:
            result = "Pass"
            passed += 1

        print(s["name"], "-", m, "-", grade, "-", result)

    print()
    print("Passed:", passed)
    print("Failed:", failed)