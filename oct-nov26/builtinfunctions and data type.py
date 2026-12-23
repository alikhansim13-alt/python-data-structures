import datetime
mydob=datetime.date(2008,3,19)

today = datetime.date.today()
age=today.year - mydob.year
print(age)

# datetime used for dob data type

# random integers

import random

for i in range(20):
    print(random.randint(5,75))



# array built in append and pop

numbers=[5,15,30,35,50,55]
numbers.append(70)
valuetoremove=numbers.pop(2)
print(numbers)
print(valuetoremove)


# extraction

line="Taha,20,Male"
temp=line.split(",")
age=temp[1]
print(int(age)+5)