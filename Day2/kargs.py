def printdate(**kwargs):
    for key,value in kwargs.items():
        print(key,value)

printdate(name="John",age=30,city="New York")