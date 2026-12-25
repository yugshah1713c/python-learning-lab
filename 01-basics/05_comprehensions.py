

####### List #######


### Syntax ###
# Genral structure [expression for item in iterable]


# Conditional structure [expression for item in iterable if condition]

numbers = [1,2,3,4,5,6]

# storing squared numbers

squared_num = [num * num for num in numbers]
print(squared_num)

# storing numbers greater than 3

greater_num = [num for num in numbers if num > 3]
print(greater_num)

# storing characters of a string

char = [char for char in "PYTHON"]
print(char)


####### Dictionary ########

### Syntax ###
# {key_expression: value_expression for item in iterable}

# key value pair for names and their lengths
names = ["yug","purav","mira"]

names_len = {name:len(name) for name in names}
print(names_len)

# key value pair for num and their square for numbers which are greater than 3
square_numbers = {num:num**2 for num in numbers if num > 3}
print(square_numbers)



####### Set #######
### Syntax ###

# storing value of set for num +5 
num_set = {num+5 for num in numbers}
print("set",num_set)
print(type(num_set))



###### Nested Comprehension ######

# nested matrix(list) to single row

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

flat_num = [num for row in matrix for num in row]
print(flat_num)


# from list to creating nested dictionary

integers = [1,2,3]

nested_dict = {x:{
    y : x * y for y in integers
    } 
    for x in integers}

print(nested_dict)