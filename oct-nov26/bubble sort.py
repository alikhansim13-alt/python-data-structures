####
# declare array first 
# initialise it then 
arrayData = [10,5,6,7,1,12,13,15,21,8]
def bubblesort(): # no parameter taken as only sorting
    for x in range (len(arrayData)):
        for i in range(len(arrayData)-1-x):
            if arrayData[i] > arrayData[ i + 1 ] :
                temp = arrayData[i]
                arrayData[i]= arrayData[i + 1]
                arrayData[i + 1] = temp 


## now descending 

arrayData = [10,5,6,7,1,12,13,15,21,8]
def bubblesort(): # no parameter taken as only sorting
    for x in range (len(arrayData)-1):
        for i in range(len(arrayData)-1-x):
            if arrayData[i] < arrayData[ i + 1 ] : # only condition changes
                temp = arrayData[i]
                arrayData[i]= arrayData[i + 1]
                arrayData[i + 1] = temp 
bubblesort()
print(arrayData)





# above one are both inefficient now efficient code

# decleration and initialisation of array 
def bubblesort():
    noswaps = False
    boundary= len(arrayData)-1
    while noswaps == False :
        noswaps = True
        for i in range(0,boundary):
            if arrayData[i] > arrayData[i + 1]:
                temp = arrayData[i]
                arrayData[i]=arrayData[i + 1]
                arrayData[i + 1]= temp
                noswaps = False
        boundary = boundary - 1

bubblesort()
print(arrayData)
