from typing import NamedTuple

class Point(NamedTuple):
    x: int
    y: int

    def __int__(self,x,y):
        self.x = x
        self.y = y

    def display(self):
        print(self.x, self.y)

a=Point(10, 20)
a.display()
a.x=23
a.display()
    