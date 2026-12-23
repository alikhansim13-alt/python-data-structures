# question 2
# DECLARE arraydata : ARRAY[0:19] OF INTEGER
import random

arraydata = [None] * 20

for x in range(len(arraydata)):
    num = (random.randint(0,100))
    arraydata[x] = num



def PrintArray(arraydata):
    print(arraydata,"")


PrintArray(arraydata)


def BubbleSort(arraydata):

    for x in range(len(arraydata)-1):
        for i in range(len(arraydata)-1-x):
            if arraydata[i] > arraydata[i+1]:
                temp = arraydata[i]
                arraydata[i+1] = arraydata[i]
                arraydata[i+1] = temp

    return True

result =BubbleSort(arraydata)
if result == True :
    print("Sorted")
    PrintArray(arraydata)


def RecuriveBinarySearch(arraydata,lower,upper,valuetofind):
    if lower > upper :
        return - 1
    else:
        midpoint = ((lower+upper)//2)
        if  valuetofind <  arraydata[midpoint] :
            upper = midpoint -1
            return midpoint - RecuriveBinarySearch(arraydata,lower,upper,valuetofind)
        else:
            lower = midpoint + 1

            return midpoint + RecuriveBinarySearch(arraydata,lower,upper,valuetofind)


number=int(input("Enter a number : "))
result =RecuriveBinarySearch(arraydata,0,20,number)
if result == -1 :
    print("not found")
else :
    print("found at ",result)


