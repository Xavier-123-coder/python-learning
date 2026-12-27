from functools import wraps

def message_before(message):

    def decorator(function):

        @wraps(function)
        def wrapper(*args, **kwargs):
            print(message)

            result = function(*args, **kwargs)

            return result

        return wrapper

    return decorator

@message_before("Processing order")
def process_order(order_id):
    print(f"Order {order_id} processed")
    return order_id

result = process_order(105)
print(result)