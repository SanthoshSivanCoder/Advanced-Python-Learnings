# ------------------------------------------------------------
# DECORATORS — COMPLETE PYTHON EXAMPLES IN ONE FILE
# ------------------------------------------------------------

# Basic example (not a decorator)
def func_before():
    pass

def func_after():
    pass

def main_func():
    func_before()
    pass
    func_after()


# ------------------------------------------------------------
# FUNCTION DECORATOR
# ------------------------------------------------------------
def operate(func):
    """Simple function decorator using closures"""

    def wrapper(*args, **kwargs):
        print("Before execution")
        result = func(*args, **kwargs)
        print("After execution")
        return result

    return wrapper


@operate
def add(a, b):
    return a + b


print(add(5, 3))


"""
Decorator summary:
-> @decorator_name is the same as: func = decorator_name(func)

Types of decorators:
1. Function decorators
2. Method decorators
3. Class decorators
4. Built-in decorators: @staticmethod, @classmethod, @property
"""


# ------------------------------------------------------------
# METHOD DECORATOR
# ------------------------------------------------------------
def wrapper_calculation(func):
    print("Method decorator applied")

    def wrapper(self, *args, **kwargs):
        part = func(self, "World")  # calling method properly with self
        print(part)
        return part

    return wrapper


class MyClass:
    @wrapper_calculation
    def calculation(self, name):
        return f"Hello {name}"


MyClass().calculation("Santhosh")


# ------------------------------------------------------------
# DECORATOR WITH ARGUMENTS (3-layer structure)
# ------------------------------------------------------------
def times(no):
    """Decorator factory: runs function multiple times"""

    def decorator(func):

        def wrapper(*args, **kwargs):
            for _ in range(no):
                func(*args, **kwargs)

        return wrapper

    return decorator


@times(5)
def rate(name):
    print(name)


rate("santhoshsivan")


# ------------------------------------------------------------
# CLASS DECORATOR
# ------------------------------------------------------------
def modify(cls):
    cls.new_attr = "Added by decorator"
    return cls


@modify
class Demo:
    pass


print(Demo.new_attr)


# ------------------------------------------------------------
# USING functools.wraps TO PRESERVE METADATA
# ------------------------------------------------------------
from functools import wraps


def my_decorator(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


@my_decorator
def greet():
    """This says hello"""
    print("Hello")


greet()
print(greet.__name__)  # 'greet'
print(greet.__doc__)   # "This says hello"
