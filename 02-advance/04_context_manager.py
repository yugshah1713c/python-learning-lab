## Context Manager Protocol ## 

## To understand it, we first need two special methods:

# 1st __enter__()
# 2nd __exit__()

# To understand these methods we need to make class

class MyContext :

    def __enter__(self):
        print("Entering the context")
        return 'hello yug'

    def __exit__(self, exc_type, exc, tb):
        print("Exiting the context")

with MyContext() : 
    print("Inside the context") 

# understanding as and the return value

with MyContext() as value: ## here value is similar to "value = MyContext().__enter__()"
    print("Inside the context")
    print(value)

# understanding __exit__() in detail

class Database:

    def __enter__(self):
        print("Connecting to database")
        return "Database Connection"

    def __exit__(self, exc_type, exc_value, traceback):
        print("Closing database")

        print("Exception Type:", exc_type) ## this will tell us exception type/class ex: "<class 'ZeroDivisionError'>"
        print("Exception Value:", exc_value) ## this will tell us the exception object ex: "division by zero"
        print("Traceback:", traceback) ## this will tell us where the exception occurs ex: "<traceback object at 0x000001B3136AA900>"


with Database():
    print("Inside db context")
    # result = 10 / 0 # this will generate error

# Note :: Notice that even though exception occurs the exit is executed

## Suppressing the exception 

# if __exit__() returns :
## - True: The exception is suppressed.
## - False or None: The exception continues propagating.

class Network:
    def __enter__(self):
        print("Connecting to network")

    def __exit__(self, exc_type, exc_value, traceback):
        print("Closing network")
        
        print("Exception Type:", exc_type) 
        print("Exception Value:", exc_value) 
        print("Traceback:", traceback)

        if exc_type is ZeroDivisionError:
            print("Handled ZeroDivisionError")
            return True 


with Network():
    print("Inside the network context")
    result = 11/0
    # print("Still running") this will be ignored as there is error is upper line


print("Program continues")


### context manager with generators 
from contextlib import contextmanager

@contextmanager
def my_context():
    print("Entering context")

    try:
        yield "hello yug"
    except ZeroDivisionError:
        print("Error handled")

    finally: ## as soon as python leaves the associated try statement finally will execute regardless of except block
        print("Exiting context")

with my_context() as value:
    print(value)

## Handling errors

# Note : here if any error occurs in with statement the it will be thrown back to the yield point


with my_context() as value:
    result = 11/0
    print(value) # this will be ignored as the error occurred in the statement above