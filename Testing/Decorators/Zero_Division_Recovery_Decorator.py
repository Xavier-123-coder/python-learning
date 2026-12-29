from functools import wraps

def handle_zero_division(fall_back):

    def decorator(function):

        @wraps(function)
        def wrapper(*args, **kwargs):
            
            try:
                result = function(*args, **kwargs)
                return result
            except ZeroDivisionError as error:
                print(f"Error: {error}")
                return fall_back
            finally:
                print("Execution finished")

        return wrapper

    return decorator

@handle_zero_division(1)
def divide(number, divisor):
    print(number)
    return number / divisor

result = divide(5, 0)
print(result)