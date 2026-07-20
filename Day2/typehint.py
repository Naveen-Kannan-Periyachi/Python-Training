from typing import Optional
def typehint(a:int,b:int)->int:
    return a+b
"""used to add two numbers"""
print(typehint(2,3))

def sample(a:Optional[int])->int:
    if a is None:
        return 0
    else:
        return a+10
print(sample(5))