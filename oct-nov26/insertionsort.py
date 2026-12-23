arrayData = [10,5,6,7,1,12,13,15,21,8]

def insertionsort():
    global arrayData

    for i in range(1,len(arrayData)):
        valuetoinsert=arrayData[i]
        holeposition = i

        while holeposition > 0 and (arrayData[holeposition-1]) > valuetoinsert :

            arrayData[holeposition]  = arrayData[holeposition-1]
            holeposition = holeposition - 1

        arrayData[holeposition] = valuetoinsert

insertionsort()
print(arrayData)