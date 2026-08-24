# CIRCULAR QUEUE CONDITIONS KE LIYE EXTRA VARIABLE ISTEMAAL HOTA HAI JISKA NAAM
# NumberofItems hai to check how many items are in the queue
# iske ilawa same hi hai







# DECLARE QueueArray : ARRAY [0:9] OF STRING
# HeadPointer,TailPointer and number_of_items are INTEGER

global HeadPointer
global TailPointer
global number_of_items
global QueueArray


QueueArray = [""] * 10
HeadPointer = 0
TailPointer = 0
number_of_items = 0

def Enqueue(DatatoAdd):
    global HeadPointer
    global TailPointer
    global number_of_items
    global QueueArray

    if number_of_items >=10 :
        return False
    
    QueueArray[TailPointer]= DatatoAdd

    if TailPointer >= 9 :
        TailPointer == 0
    else:
        TailPointer= TailPointer + 1

    number_of_items = number_of_items + 1
    return True


def Dequeue():
    global HeadPointer
    global TailPointer
    global number_of_items
    global QueueArray

    if number_of_items == 0 :
        return False

    if HeadPointer >=9:
        HeadPointer = 0

    else:
        item = QueueArray[TailPointer]   
        HeadPointer = HeadPointer + 1

        number_of_items = number_of_items - 1    #LINE 59 AND 62# HAMESHA PEHLA INCREMENT KRNA YA VARIABLE UPDATE KRNA   
        return item                             # BAA MAIN RETURN