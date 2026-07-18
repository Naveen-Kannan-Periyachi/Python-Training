def validate_customer(customer):
    if customer.get('name') and customer.get('email'):
        return True
    else:
        return False

if __name__ == "__main__":
    print("Customer validation")