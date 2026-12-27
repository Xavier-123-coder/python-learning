from functools import wraps

def handle_value_error(fall_back):

    def decorator(function):

        @wraps(function)
        def wrapper(*args, **kwargs):

            try:
                result = function(*args, **kwargs)
                return result
            except ValueError as error:
                print(f"Error detected: {error}")
                return fall_back
            finally:
                print("Finished")

            
        return wrapper

    return decorator

@handle_value_error(0)
def process_order(order_id):
    print(f"Processing order {order_id}")
    raise ValueError("Invalid order")

result = process_order(105)
print(result)
print("Program continues")