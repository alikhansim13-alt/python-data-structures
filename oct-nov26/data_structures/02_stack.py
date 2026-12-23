# LIFO Kabab in a plate one upon another u take the last kabab that was on the plate 
# toh us tareeqe se sbse pehla kabab sbse end main uthaya gaya so Last in First out ( theory for last kabab

# FIFO  ab gye ho KFC aur line main first first in first out so FIFO
# LIFO u went into at the very last but came outside the first so LIFO

# FIFO main apko 2 pointers chahiye hote hai aik jabke lifo main aik hi pointer


# LIFO METHOD ABOVE

# Jab ap stack pointer ki value 0 rkhte ho toh during push its value and no. of push u did will 
# be same till u push the whole stack being full tab jake stack pointer will be 5 in this case
# outside the stack and after u will do another push it will give errorrrrrrrr.



# When u write stack pointer=-1 value of stack size and pointer at very
# full is 4=4 same so during pop u have to print or read first and then
# decrement else it wont



# STARTPOINTER = 0
# Push : write value then increment
# Pop : decrement then read value

# STARTPOINTER = -1
# Push : increment then write value
# Pop : read value then decrement

# alternative method to write lifo code there is no fifo in stack it is in queue

# QUESTION OF THE DAY
# 10 integer elements
# 1D array
# stackpointer initialised to 0


# DECLARE StackData : ARRAY [0:9] of INTEGER
# Stack Pointer : INTEGER  

global StackData
global StackPointer

StackData = [0] * 10
StackPointer = 0

def PrintArray():
    global StackData
    global StackPointer
    print(StackPointer)

    for i in range(0,10):
        print(StackData[i])


def Push(value):
    global StackData
    global StackPointer
    
    if StackPointer > 9:
        return False
    else:
        StackData[StackPointer] = value
        StackPointer = StackPointer + 1
        return True


for x in range(0,11):
    value = int(input("Enter the number:  "))
    temp = Push(value)                              # Calling push
    if temp == True:
        print(" Successfully added")
    else:
        print("Stack is full")


PrintArray()


def Pop():
    global StackData
    global StackPointer
    if StackPointer == 0 :
        return -1
    else:
        StackPointer= StackPointer - 1
        item = StackData[StackPointer]
        return item

item = Pop()
while item != -1:
    print(item)                             # Calling pop
    item = Pop()

print("Stack is empty ")
