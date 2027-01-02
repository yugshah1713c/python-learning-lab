########## Iterator ##########

## Iterable : An iterable is an object that can return an iterator using iter()
## Examples: list, tuple, string, dictionary, set

## Iterator : An iterator is an object that produces elements one at a time
## It remembers its current position and retrieves the next element using next()

## Iterator Protocol ##
## __iter__() and __next__() are special methods used to implement
## custom iterators. We will implement these using classes when learning OOP

## understanding next() and iter()

number = [10,20,30,40,50]
iterator = iter(number)

try :
    print(next(iterator))
    print(next(iterator))
    print(next(iterator))
    print(next(iterator))
    print(next(iterator))
    print(next(iterator)) ## Note : Once an iterator is exhausted, calling next() again doesn't restart it and generates StopIteration error
except StopIteration:
    print("the last number has been printed")


## For loop internals ##

# for loop uses iter() method under the hood

language = 'python'
for lang in language:
    print(lang)

# This works on the same principle as this

iterator = iter(language)
print("using for loop internal illustration")
while True:
    try:
        lang = next(iterator)

    except StopIteration:
        break

    print(lang)



########## Generators ##########

# Note : A generator is a convenient way to create an iterator using a function and the yield keyword

## Example ##

def num():
    yield 10
    yield 20

gen = num()
print(gen)
print(next(gen))
print(next(gen))

## yield from keyword use case ##

def num2():
    yield 30
    yield 40

def main():
    yield from num()
    yield from num2()

gen2 = main()

for num in gen2:
    print(num)


## generator send method use case ##

def num_check():
    while True:
        number = yield

        if number % 2 == 0:
            print("Even")
        else:
            print("Odd")

num_check_gen = num_check()
print(next(num_check_gen)) 
# Returns None because the generator is paused at yield
# The yield expression receives the value sent by send()

num_check_gen.send(20)
num_check_gen.send(15)
num_check_gen.send(22)
num_check_gen.send(1021)


## generator close method use case ##

## Note : it is used for closing infinitely yielding generators

def run():
    while True:
        yield "generator is running"

gen = run()

print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
gen.close() # by this python inject a special exception called 'GeneratorExit'
# Note : print(next(gen)) It will generate StopIteration error


## generator throw method use case ##

## It allows us to inject an exception into a generator at the point where it is currently suspended

def my_generator():
    print("Generator started")

    try:
        yield 10
        yield 20
        yield 30

    except ValueError:
        print("ValueError received inside generator")

gen = my_generator()

print(next(gen))
gen.throw(ValueError)

# throw() injects the specified exception at the generator's
# current suspension point

# If the generator catches the exception and terminates,
# StopIteration is raised by throw()

# Note : these methods resumes the generators
#        1st next()
#        2nd send()
#        3rd throw()