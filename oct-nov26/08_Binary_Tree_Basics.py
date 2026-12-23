# 2 codes 
# addition and searching only 

# it consists of two nodes left and right and one root

# Adding a value to a binary tree
# start comparing from the root
# if value is greater than root then move right
# if value is smaller than root then move left

# while comparing take this as an example before adding val that
# bethne se pehle check krein jaga hai bi ke nhi



##########-ADDING NODE-#######

# freenode increment till tree is full
# rootpointer
# currentpointer


#####-searching node-#####

#P.P Q




# oop plus binary 

class Node ():
    # PRIVATE LeftPointer : INTEGER
    # PRIVATE Data : INTEGER
    # PRIVATE RightPointer : INTEGER

    def __init__(self,Data):
        self._Data = Data
        self._LeftPointer = -1
        self._RightPointer = -1

    def GetLeft(self):
        return self._LeftPointer

    def GetRight(self):
        return self._RightPointer

    def GetData(self):
        return self._Data

    def SetLeft(self,LeftPointer):
        self._LeftPointer = LeftPointer

    def SetRight(self,RightPointer):
        self._RightPointer = RightPointer

    def SetData(self,NewData):
        self._Data = NewData

class TreeClass():
    # DECLARE Tree : ARRAY [ 0: 19] OF Node
    # DECLARE FirstNode : INTEGER
    # DECLARE NumberNodes : INTEGER


    def __init__(self):
        self._FirstNode = -1
        self._NumberNodes = 0
        self._Tree = []
        for x in range(20):
            self._Tree.append(Node(-1))

    def InsertNode(self,NewNode):
        # binary tree code with oop
        # first check if u have space or not
        if self._NumberNodes <=19 :
            # insert node
            self._Tree[self._NumberNodes] =NewNode

            # check if its the firstnode

            if self._FirstNode == -1 :
                self._FirstNode = 0
            else:
                # flag looping
                Placed = False
                CurrentPointer = self._FirstNode
                while Placed == False :
                    if NewNode.GetData() < self._Tree[CurrentPointer].GetData():
                        if self._Tree[CurrentPointer].GetLeft() == -1 :
                            self._Tree[CurrentPointer].SetLeft(self._NumberNodes)
                            Placed = True
                        else :
                            CurrentPointer = self._Tree[CurrentPointer].GetLeft()

                    else:
                        if self._Tree[CurrentPointer].GetRight() == -1 :
                            self._Tree[CurrentPointer].SetRight(self._NumberNodes)
                            Placed = True
                        else:
                            CurrentPointer = self._Tree[CurrentPointer].GetRight()

            self._NumberNodes = self._NumberNodes + 1
        else:
            print("Tree is full")


        # last part

    def OutputTree(self):
        if self._NumberNodes == 0 :
            print(" no nodes available")
        else:
            for x in range(self._NumberNodes):
                print("Left Pointer is ",self._Tree[x].GetLeft())
                print("Right Pointer is ",self._Tree[x].GetRight())
                print("Data : ",self._Tree[x].GetData())

TheTree=TreeClass()
TheTree.InsertNode(Node(10))
TheTree.InsertNode(Node(11))
TheTree.InsertNode(Node(5))
TheTree.InsertNode(Node(1))
TheTree.InsertNode(Node(20))
TheTree.InsertNode(Node(15))

TheTree.OutputTree()