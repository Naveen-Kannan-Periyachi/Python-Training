from typing import Callable

def sum(a:int,b:int)->int:
    return a+b

def add(a:Callable[[int,int],int],b:int,c:int)->int:
    return a(b,c)

print(add(sum,2,3))