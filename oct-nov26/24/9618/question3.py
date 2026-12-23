#
global QueueData
global QueueHead
global QueueTail

QueueData = []
for x in range(20):
    QueueData.append("")

QueueHead = -1
QueueTail = -1

def Enqueue(Datatoadd):
    global QueueData
    global QueueHead
    global QueueTail

    if QueueTail == -1 :
        QueueTail = 0

    if QueueTail < 20 :
        if QueueHead == -1 :
            QueueHead = 0

        QueueData[QueueTail] = Datatoadd
        QueueTail = QueueTail + 1
        return True
    else :
        return False

def Dequeue():
    global QueueData
    global QueueTail
    global QueueHead

    if QueueHead == -1 :
        return "false"
    else:
        item = QueueData[QueueHead]
        QueueHead = QueueHead + 1

    if QueueHead == QueueTail :
        QueueTail = -1
        QueueHead = -1
    
    return item 


def StoredItems():
    global QueueHead
    global QueueData
    global QueueTail

    InvalidCount = 0
    for x in range(10):
        Sum = 0
        Data = int(input("Enter data : "))
        Total1 = (Data[0] * 1) + (Data[2] *1) + (1 * Data[4])
        Total2= (Data[1]*3)+(Data[3]*3) + (Data[5]*3)
        Sum = Total1 + Total2
        CheckDig = int(Sum/10)
        if CheckDig == 10 and Data[6] == "X" or CheckDig == Data[6]:
            result = Enqueue(Data[0:6])

            if result == True :
                print("Data added")
            else :
                print("Queue is full")
        else:
            InvalidCount = InvalidCount + 1

    print(InvalidCount)

StoredItems()

flag = Dequeue()
if flag == "False" :
    print("Queue is empty")
else:
    print("Dequeue value : ",flag)



