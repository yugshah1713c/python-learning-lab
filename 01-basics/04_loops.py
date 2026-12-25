for i in range(2,11,2):
    print(i)



prices = [120, 50, 200, 80]

sum = 0
for price in prices:
    sum += price

print(sum)


### taking number from the user until the selected number is matched

selected_number = 7

user_number = int(input("enter your number\n"))

while True:
    if selected_number == user_number:
        print("you won")
        break
    else:
        user_number = int(input("enter your number\n"))


for i in range(1,11):
    if i == 3 or i == 7:
        continue

    print(i)