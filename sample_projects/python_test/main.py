def authenticate():
    """This function authenticates user"""
    validate_credentials()  # Defined
    generate_token()       # Defined
    send_email()          # NOT DEFINED - ERROR!

def validate_credentials():
    return True

def generate_token():
    return "token_123"

def unused_function():
    """This function is never called - DEAD CODE"""
    return "unused"

def process_data(data):
    """This function returns value but result is ignored - DATA FLOW ERROR"""
    return data * 2

def bad_flow():
    process_data([1, 2, 3])  # Return value ignored - ERROR!