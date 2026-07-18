from src.invoice import val_cus as val
from src.invoice import cal_tax as tax
import os
from dotenv import load_dotenv
load_dotenv()

def main():
    validate_cus= val.validate_customer({'name':os.getenv('name'),'email':os.getenv('email')})
    if validate_cus:
        print("Customer is valid")
        amount=1000
        calculated_tax=tax.cal(amount)
        print(f"Calculated tax for amount {amount} is: {calculated_tax}")
    else:
        print("Customer is not valid")


if __name__ == "__main__":
    main()
