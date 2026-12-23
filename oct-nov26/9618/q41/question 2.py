# Q2 
class Picture():
    # PRIVATE Description : STRING
    # PRIVATE Width : INTEGER
    # PRIVATE Height : INTEGER
    # PRIVATE FrameColour : STRING

    def __init__(self,Description,Width,Height,FrameColour):
        self._Description = Description
        self._Width = Width
        self._Height = Height
        self._FrameColour = FrameColour

    def GetDescription(self):
        return self._Description

    def GetHeight(self):
        return self._Height

    def GetWidth(self):
        return self._Width

    def GetColour(self):
        return self._FrameColour

    def SetDescription(self,newdescription):
        self._Description = newdescription


# DECLARE Pictures : ARRAY[0:100] OF Picture

Pictures = []
file = open("Pictures.txt","r")
try:
    def ReadData(self):
        count = 0
        description = file.readline()
        width = int(file.readline())
        height = int(file.readline())
        colour = file.readline()
        Pictureobject=Picture(description,width,height,colour)
        self._Pictures.append(Pictureobject)
        count = count + 1
        return count
except IOError :
    print("File not found")

file.close()
# main program

colour =input("Enter frame colour : ")
maxwidth= int(input("Enter max width"))
maxheight = int(input("Enter height : "))



for i in range(0,len(Pictures)):
    ReadData(Pictures)
    if colour.upper() == Pictures.GetColour.upper() and Pictures.GetWidth() <= maxwidth and Pictures.GetHeight() <=maxheight :
        description=Pictures.GetDescription()
        print("Description of colour is ",G)
