########       Decorators       ########

# Note : decorators are based on the concepts of higher order function and closures(wrapper holds func from enclosing function even after finishing)


## Meaning ##

# A decorator is a function that takes another function as input, wraps it inside a new inner function (adding extra behavior before and/or after it), and returns the wrapper function.

## Example ##

def my_decorator(func):

    def wrapper():
        print("function is starting")

        result = func()

        print("function is ended")
        return result

    return wrapper


@my_decorator
def greet():
    print(f"hello yug shah")

greet()

## @ syntax ##

# so this 
# @my_decorator
# def greet():
#     print(f"hello yug shah")
# is same as this
# greet = my_decorator(greet) ### now greet belongs to the wrapper function not the original function greet
# greet()

## with arugments (timer function) ##
import time

def timer(func):
    def wrapper(*args,**kwargs):
        start = time.perf_counter()

        result = func(*args,**kwargs)

        end = time.perf_counter()
        print(f"function executing time is {end - start}")

        return result
    return wrapper

@ timer
def add(a,b):
    return a+b

result = add(2,3)

print(result)

print(add.__name__)# here you can see that now name add belongs to the wrapper function not the original add function 



## parameterized decorators (running decorated function as per decorator)

def repeat(times):
    def decorator(func):
        def wrapper(*args,**kwargs):
            for i in range(times):
                func(*args,**kwargs)
        return wrapper
    return decorator

@repeat(3)
def welcome():
    print("welcome yug")

welcome()


# So this:
# @repeat(3)
# def welcome():
#     print("Hello Yug")
#
# Is equivalent to:
# welcome = repeat(3)(welcome)
#
# Step-by-step:
# temp = repeat(3)       # Returns decorator function
# welcome = temp(welcome)    # Returns wrapper function
# welcome()                # Executes wrapper
#
# The wrapper retains 'times' and the original 'welcome' function through its closure.
print(welcome.__code__.co_freevars)
print(welcome.__closure__)


## functools.wraps ##

from functools import wraps

def my_decorator(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        print("Before function execution")

        result = func(*args, **kwargs)

        print("After function execution")

        return result

    return wrapper


@my_decorator
def greet(name):
    """Greets the user."""
    print(f"Hello {name}")


greet("Yug")

print(greet.__name__)
print(greet.__doc__)
print(greet.__wrapped__)

# Note : hence the @wraps preserves the metadata of original function
