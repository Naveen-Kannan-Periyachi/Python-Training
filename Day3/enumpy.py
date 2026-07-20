from enum import Enum

class Color(Enum):
    Red="Red"
    Blue="Blue"
    Green="Green"

print(Color.Red)
print(Color.Red.value)
