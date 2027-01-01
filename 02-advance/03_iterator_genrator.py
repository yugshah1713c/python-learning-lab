########## Iterator ##########

## iterable :  Iterable is the object on which iteration can be performed

## iterator : An iterator is an object that produces elements one at a time. It remembers its current position and knows how to retrieve the next element.

## __iter__() and __next__() ## this method with __ is used in making class

number = [10,20,30,40,50]
iterator = iter(number)

try :
    print(next(iterator))
    print(next(iterator))
    print(next(iterator))
    print(next(iterator))
    print(next(iterator))
    print(next(iterator)) ## Note : Once an iterator is exhausted, calling next() again doesn't restart it and genrates stopiteration error
except StopIteration:
    print("the last number has been printed")


## For loop interals ##

# for loop uses iter() method under the hood

language = 'python'
for lang in language:
    print(lang)

# This is work on the same principle as this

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


## yield send keyword use case ##

def num_check():
    while True:
        number = yield

        if number % 2 == 0:
            print("Even")
        else:
            print("Odd")

num_check_gen = num_check()
print(next(num_check_gen)) # none because it is stoppen number = yield

num_check_gen.send(20)
num_check_gen.send(15)
num_check_gen.send(22)
num_check_gen.send(1021)


## yield close keyword use case ##
## Note : it is used for closing infinitly yielding generators

def run():
    while True:
        yield "generator is running"

print(next(run))
print(next(run))
print(next(run))
print(next(run))