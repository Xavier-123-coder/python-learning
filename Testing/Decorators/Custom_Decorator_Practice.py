from functools import wraps

def log_execution(function):
    
    @wraps(function)
    def wrapper(*args, **kwargs):
        
        print(f"Starting: {function.__name__}")
        
        result = function(*args, **kwargs)

        print(f"Ending: {function.__name__}")

        return result
    
    return wrapper

@log_execution
def calculate_total(price, quantity=1):
    """Calculate the final price"""
    return price * quantity

final_result = calculate_total(12, quantity=3)

print(final_result)
print(calculate_total.__name__)
print(calculate_total.__doc__)