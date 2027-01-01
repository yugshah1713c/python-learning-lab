#### Difference between is and == ####

# is :: this operator refers to the memory reference comparision
# == :: this operator refers to the value comparison 

a = [1,2,3]
b = a

print(a is b)
print(a == b)

# Note :: if two variables are true for is then they will be always true for ==

#### Short-circuit ordering ####

num = 0

if num !=0 and num > 2:   # here python just check the first condition and doesnt go onto second becuase and should have both condition true to execute else it doesnt work and the operator or will work if one condition is true
    print("can be divisible")
else:
    print("Cant be divisible")



day = "sunday"

if day == "monday":
    print("monday")

elif day == "tuesday":
    print("tuesday")

elif day == "wednesday":
    print("wednesday")

elif day == "thursday":
    print("thursday")

elif day == "friday":
    print("friday")

elif day == "saturday":
    print("saturday")

elif day == "sunday":
    print("sunday")

else:
    print("not in week")

# note if the condition is true then python wont check the conditions below it

### Ternary Expression (One-Line if-else)

# palindrom program 

num_string = "122"

reverse_num = num_string[::-1]

print("palindrom number" if num_string == reverse_num else "non palindrom number")

