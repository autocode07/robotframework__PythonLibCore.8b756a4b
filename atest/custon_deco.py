import functools


def custom_deco(arg1, arg2):
    print(arg1, arg2)

    def actual_decorator(func):
        """TODO: Implement this function"""
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return wrapper
    return actual_decorator
