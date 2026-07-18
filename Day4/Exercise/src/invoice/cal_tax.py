from dotenv import load_dotenv
import os
load_dotenv()

def cal(amount):
    tax = amount*float(os.getenv('tax'))
    return tax

if __name__ == "__main__":
    print("Calculated tax is: ")