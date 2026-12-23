TreeArray=[[-1,None,-1] for x in range(50)]
FreeNode = 0
RootPointer = -1

def AddNode(Datatoadd):
    global TreeArray
    global FreeNode
    global RootPointer

    Datatoadd=input("Enter data u want to add : ")
    if FreeNode < len(TreeArray) - 1 :
        TreeArray[FreeNode][0] = -1
        TreeArray[FreeNode][1] = Datatoadd
        TreeArray[FreeNode][2] = -1

        if RootPointer == -1 :
            RootPointer = FreeNode

        else :
            Placed = False
            CurrentPointer = RootPointer
            while Placed == False :
                if Datatoadd < TreeArray[CurrentPointer][1] :
                    if TreeArray[CurrentPointer][0] == -1 :
                        TreeArray[CurrentPointer][0] = FreeNode
                        Placed = True
                    else :
                        CurrentPointer = TreeArray[CurrentPointer][0]
                elif Datatoadd > TreeArray[CurrentPointer][1] :
                    if TreeArray[CurrentPointer][2] == -1 :
                        TreeArray[CurrentPointer][2] = FreeNode
                        Placed = True
                    else :
                        CurrentPointer = TreeArray[CurrentPointer][2]
        FreeNode = FreeNode + 1
    else : 
        print("Array is full")



try:
    file=open("TreeData.txt","r")
    for line in file :
        AddNode(int(line.strip()))
    file.close()
except IOError :
    print("file not found")

def WriteAlltoFile():
    global TreeArray,FreeNode
try:
    file=open("Tree.txt","w")
    for x in range(FreeNode):
        Line_to_write = str(TreeArray[x][0])+ ","+ str(TreeArray[x][1])+ ","+ str(TreeArray[x][2])+ "\n"
        file.write(Line_to_write)
    file.close()
except IOError : 
    print("Not found")

WriteAlltoFile()





