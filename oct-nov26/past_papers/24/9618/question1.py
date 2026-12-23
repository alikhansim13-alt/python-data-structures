# DECLARE DataStored : ARRAY [0:19] OF INTEGER
# DECLARE NumberItems : INTEGER

DataStored = [0]* 20
NumberItems = 0

def Initialise():
    global DataStored
    global NumberItems
    for x in range(5):
        Number = int(input("Enter Number :"))
        if Number >= 1 and Number <= 20 :
            DataStored[x] = Number
            NumberItems = NumberItems + 1
    print(DataStored)

Initialise()

def BubbleSort():
    global DataStored
    for x in range(len(DataStored)-1):
        for i in range(len(DataStored)-1-x):
            if DataStored[i] > DataStored[i+1] :
                temp = DataStored[i]
                DataStored[i] = DataStored[i+1]
                DataStored[i+1] = temp

BubbleSort()
print(DataStored)