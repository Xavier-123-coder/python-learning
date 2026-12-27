from functools import wraps

def repeat(times):

    def decorator(function):

        @wraps(function)
        def wrapper(*args, **kwargs):
            
            for _ in range(times):
                result = function(*args, **kwargs)

            return result
        
        return wrapper
    
    return decorator

@repeat(3)
def calculate_total(price, quantity=1):
    print("Calculating...")
    return price * quantity

final_result = calculate_total(12, quantity=3)
print(final_result)