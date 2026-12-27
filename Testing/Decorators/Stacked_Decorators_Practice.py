from functools import wraps

def log_activity(function):

    @wraps(function)
    def wrapper(*args, **kwargs):
        
        print("Activity started")

        result = function(*args, **kwargs)

        print("Activity finished")

        return result

    return wrapper

def log_details(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        print("Entering function")

        result = function(*args, **kwargs)

        print("Leaving function")

        return result

    return wrapper

@log_activity
@log_details
def process_order(order_id):
    print(f"Processing order {order_id}")
    return order_id

result = process_order(105)
print(result)