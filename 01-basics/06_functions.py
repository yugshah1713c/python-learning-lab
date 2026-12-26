################ Genral(positional) function ################


# syntax #
#   def func_name(a,b,parameters):
#   function_logic

# print vs return keyword

# 1. print (add two numbers)

def add(a,b):
    result = a+b
    print(result)

add(2,3)


# 2. return (multiply two numbers)

def multiply_add(a,b):
    return a*b , a+b

result_mul , result_add = multiply_add(3,2) #  by this you can have 2 values store in 2 variable
print("multiply",result_mul,"add",result_add)


################ default function ################

## greetings

def greet(name="yug"):
    return("Hello "+name)

print(greet())
print(greet("Rahul"))

################ keyword function ################

def student_details(name,age,roll_no,marks):
    print("name =",name,"age =",age,"roll_no =",roll_no,"marks =",marks)


student_details("Yug",18,37,100)#### here order is important else typeError will raise
student_details(age=18,marks=100,roll_no=21,name="Rahul")


################ combination of positional and keyword argument ################


student_details("jenish",roll_no=7,age=18,marks=20)


################ strict need of positional or keyword arguments ################
# / = ensures the parameters before this should be positional argument
# * = ensures the parameters after this should be keyword argument

def employee(name,salary,/,department):
    print("name",name,"salary",salary,"department",department)

employee("yug",150000,"AI-ML")
# employee("deep",salary =150000,department="AI-ML") Raises typeError


def marks(linear_algebra,stats,*,probability):
    print("linear_algebra",linear_algebra,"stats",stats,"probability",probability)

marks(100,99,probability=98)
# marks(100,99,98) Raises typeError


################ *args function ################

# Used when the arguments are not know OR *args collect extra positional arguments 

def args(*args):
    print(args)

args(1,2,3,4,5)


def extra_arguments(a,b,*args):
    print("First two values",a,b)
    for i in args: # This tells args are iteratable(loops can be used on them)
        print(i)

extra_arguments(1,2,3,4,5)


################ **kwargs function ################

# Used when the keyword arguments are not know 

def student_info(*args,name,**kwargs):
    print("name",name)
    print("Extra keywords argments",kwargs)
    print("Extra arguments",args)

student_info(19,
            20,
            name="yug",###### notice  this will be printed seperately and not in kwargs
            roll_no=37,
            department = "CS")


################ Argument unpacking ################


def display(name,age,city):
    print("name =",name,"age =",age,"city =",city)

#### List Example ####


my_list = ["yug",18,"rajkot"]

display(*my_list)


#### Dictionary Example ####

my_dict = {
    "name":"yug",
    "age" : 18,
    "city" : "mumbai"
}

display(**my_dict)



################ Shared References ################

def process(data):
    another_name = data

    another_name.append(100)


numbers = [10, 20, 30]

process(numbers)

print(numbers)

# note the function will modified the mutable object for example list 

############################################## Advance functions  ##################################################

################  High order function ################

# this are function which takes or return another functions

def greet():
    return "Hello yug"

def disp(func):
    msg = func() + " good morning"
    print(msg)

disp(greet)



################  Type Annotations ################

# note this doesnt enfore the datatypes on python but provide information for developers

# General syntax

#def func_name(parameter1 : data_type, parameter2 : data_type) ->  return_datatype:
#     return logic


# Int example

def add_num(a:int , b:int) -> int:
    return a+b

print(add_num(2,3))


# dict example

stud_dict = {
    "name" : "yug",
    "roll_no" : 37
}

def stud_detail(stud_dict : dict[str, str| int]) -> str:
    name = stud_dict["name"]
    print("Student name is",name)

stud_detail(stud_dict)