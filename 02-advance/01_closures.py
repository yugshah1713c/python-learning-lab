def outer_func(msg):
    message = msg

    def inner_func():
        print(message)

    return inner_func

hi_func = outer_func("hi yug") # here the inner function is returned so the inner function cant access the message but as inner function is using the variable of outer scope so the variable of outer scope is stored in heap object called cell and Python attaches a tuple of those cell objects directly to the inner function under a hidden attribute called __closure__. 

hi_func()
print(hi_func.__code__.co_freevars)# the variable used for the closure or the variable which is in the backpack of inner_func
print(hi_func.__closure__)
print(hi_func.__closure__[0].cell_contents)#the value of the variable of outer function which is beign used by the inner function



hello_func = outer_func("hello yug")
hello_func()
print(hello_func.__code__.co_freevars)# the variable used for the closure or the variable which is in the backpack of inner_func
print(hello_func.__closure__)
print(hello_func.__closure__[0].cell_contents)#the value of the variable of outer function which is beign used by the inner function
#.note:: When we have more variable of outer function in inner function's backpack this __closure__[0]  can be increased 
# example :: print(hello_func.__closure__[1].cell_contents)