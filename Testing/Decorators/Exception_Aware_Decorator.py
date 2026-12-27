from functools import wraps

def log_execution(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        print("Starting")

        try:
            result = function(*args, **kwargs)
            return result
        except ValueError as error:
            print(f"Error detected {error}")
            raise
        finally:
            print("Finished")

    return wrapper

@log_execution
def process_order(order_id):
    print(f"Processing order {order_id}")
    raise ValueError("Invalid order")

try:
    process_order(105)
except ValueError:
    print("order could not be processed")

print("Program continues")