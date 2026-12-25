########### Numbers ############

num1 = 31
print(type(num1))


# Immutable

a = 19
print(id(a))
a=20
print(id(a))

# print(a+"5") typeError


########### Strings ###########

str = "python"
print(type(str))

# Immutable

str1 = "yug"
print(id(str1))

str1 = "jenish"
print(id(str1))

print(str1+str1)



########### List ##############

person_1 = ["yug shah",18,"BSC-IT"]

print(person_1[0])

yug = person_1[0] 
print(yug)


# share same memory address and are mutable

clg_Student = person_1

print("person_1 memory refrence",id(person_1))
print("clg_student memory refrence",id(clg_Student))

clg_Student.append("rajkot")

print(person_1)

num = [0,1,2,3,4,5,6,7,8,9,10]

print(num.pop())# removes last element
print(num.remove(1))# removes the given number if there and returns nothing
print(num)
num[1:1] = [1]
print(num)

### sliceing

print(num[0:6])# goes from 0 upto 6
print(num[0:6:2])# goes from 0 till 6-1 and take jump of 2
print(num[::])# takes full list
print(num[7:0:-1])# print in reverse
print(num[::-1])# reverse whole list

# num[0:8] = ["hi"]  this will mutate list from numbers at indexs 0 to 7 to hi
# print(num) 

modified_num = ["hello"] + num[0:6]

print(modified_num)


nested_list = [1,2,3,[4,5,6],[7,8,9]]

print(nested_list)
print(nested_list[3][0:1])



############### tuple ###########

my_tuple = (1,2,3,4)
print("my tuple",my_tuple)

copy_tuple = my_tuple

print(copy_tuple is my_tuple)# so both share same memory address
print(copy_tuple == my_tuple)# and the values are also equal

# my_tuple[0] = 2; TypeError: 'tuple' object does not support item assignment

print(my_tuple[0:])
print(my_tuple[0:3])

#### slicing is same as list

## interesting case

interesting_tuple = (0,[1,2,3,4],2,3,4,5)
print(interesting_tuple)

interesting_tuple[1].append(5)
print(interesting_tuple)

interesting_tuple[1][0:]=[1]
print(interesting_tuple)


####### dictionary #######

student = {
    "name" : "yug",
    "age" : 18,
    "course" : "BSC-IT"
}
print(student)
print(type(student))


student["city"] = "rajkot"
print(student)


student["age"] = 19 # replaced the age
print(student)

# print(student['roll_no']) # generates an keyerror

print(student.get('roll_no',"not available")) # not genrates error instead return the 2nd argument


### mutable

student['city'] = "mumbai"
student.pop('age')

print(student)


items = student.items()# return key value pair list
keys = student.keys()# return keys list
values = student.values()# return values list
print(values)

last_item = student.popitem()# remove and return last item in dict
print(last_item)

# note list can be values in dict but cant be keys ::: Python dictionaries locate keys by calculating a numeric fingerprint (a hash) from the key's contents. Because a list can change after it is created, its hash would change too, breaking dictionary lookups and raising TypeError: unhashable type: 'list'.


########### Sets ############


numbers = {1, 2, 3, 4, 5}

print(numbers)
print(type(numbers))

numbers.add(7)
print(numbers)

numbers.add(2)## duplicates values are not allowed
print(numbers)

# numbers[0] = 9  indexing is not supported in sets as they are based on hash values
# print(numbers)

numbers.discard(7)
print(numbers)

##### Sets operation ####

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# 1. union
print("union")

print(a.union(b))
print(a | b)

# 2.intersection
print("intersection")

print(a.intersection(b))
print(a & b)

# 3. diffrence : elements in a but not in b
print("diffrence")

print(a.difference(b))
print(a-b)

# 4. symmetric diffrence : elements in either set but not in both
print("symmetric diffrence")

print(a.symmetric_difference(b))
print(a ^ b)

