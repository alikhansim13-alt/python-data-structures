# Adding a node 
# we have two linked lists 
# one : holding the data 
# second : emptylist
# Condition for empty list to find whether it is full or empty
# if emptylist ki value is either way outside index range
# then emptylist is full there is no empty list left
# or u could use if emptylist == -1 :
# it is the pointer value



# emptylist = Pointer[emptylist] to increment emptylist pointer

class node :
    # PUBLIC Data : INTEGER
    # PUBLIC NextNode : INTEGER

    def __init__(self,DataP,NextNodeP):
        self.Data = DataP
        self.NextNode = NextNodeP


# DECLARE LinkedList : ARRAY[0:9] of node
LinkedList= [node(1,1),node(5,4),node(6,7),node(7,-1),node(2,2),node(0,6),node(0,8),node(56,3),node(0,9),node(0,-1)]

startpointer = 0
emptylist = 5

def addNode(currentPointer):
    global LinkedList
    global emptylist

    data = int(input("Enter the Data to Add:")) 

    if emptylist == -1 :
        return False

    else:
        freelist=emptylist
        emptylist=LinkedList[emptylist].NextNode

    newnode=node(data,-1)

    LinkedList[freelist] = newnode


    Previouspointer = 0 
    while currentPointer != -1 :
        Previouspointer = currentPointer
        currentPointer = LinkedList[currentPointer].NextNode


    LinkedList[Previouspointer].NextNode = freelist
    return True


####################
# LINKED LIST DELETION

def Deletenode(currentPointer):
    global LinkedList
    global emptylist

    Datatosearch = int(input("Enter data to be searched : "))
    Previouspointer = 0
    currentPointer = startpointer

    while currentPointer != -1 and LinkedList[currentPointer].Data != Datatosearch :
        Previouspointer = currentPointer
        currentPointer= LinkedList[currentPointer].NextNode

    if currentPointer == -1 :
        return False

    if currentPointer == startpointer :
        startpointer = LinkedList[startpointer].NextNode
    else:
        LinkedList[Previouspointer].NextNode = LinkedList[currentPointer].NextNode

    LinkedList[currentPointer].Data = 0
    LinkedList[currentPointer].NextNode = emptylist
    emptylist = currentPointer
    return True


print(addNode(2))