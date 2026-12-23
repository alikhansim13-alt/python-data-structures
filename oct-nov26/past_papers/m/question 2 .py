class Avatar():
    # PRIVATE TheName : STRING
    # PRIVATE Glasses : BOOLEAN 
    # PRIVATE Hair : STRING
    # PRIVATE Age : INTEGER

    def __init__(self,TheName,Glasses,Hair,Age):
        self._TheName = TheName
        self._Glasses = Glasses
        self._Hair = Hair
        self._Age = Age

    def GetName(self):
        return self._TheName
    
    def GetAge(self):
        return self._Age

    def MeetCriteria(self,Glasses,HairColour):
        if self._Glasses == Glasses and self._Hair == HairColour :
            return True
        else :
            return False


AvailableAvatars=[]
def LoadAvatars():
    global AvailableAvatars
try:
    file=open("Avatar.txt","r")
    for line in file :
        Data=(line.strip()).split()
        if Data[1] == "True" :
            Data[1] = True
        else:
            Data[1] = False
        Name = Data[0]
        Glasses =(Data[1])
        Hair = Data[2]
        Age = int(Data[3])
        Avatardetail=Avatar(Name,Glasses,Hair,Age)
        AvailableAvatars.append(Avatardetail)

    file.close()
except :
    print("File not found ")

LoadAvatars()

OptionAvatar = []
def EnterChoices():
    global AvailableAvatars, OptionAvatars, OptionNumberAvatars
    
    # 1. Clean input validation for glasses
    Valid = False
    while not Valid:
        GlassesChoice = input("Do you want them to wear glasses? (yes/no): ").lower()
        if GlassesChoice == "yes":
            TheGlasses = True
            Valid = True
        elif GlassesChoice == "no":
            TheGlasses = False
            Valid = True
        else:
            print("Invalid, enter yes or no")

    # 2. Clean hair choice using a list lookup trick (replaces 6 elif lines!)
    HairList = ["", "black", "blonde", "brown", "pink", "red", "green"]
    HairChoice = 0
    while HairChoice < 1 or HairChoice > 6:
        HairChoice = int(input("What colour hair? (1-6): "))
        if HairChoice < 1 or HairChoice > 6:
            print("Invalid choice. Enter between 1 and 6.")
            
    TheHair = HairList[HairChoice]

    # 3. Clean object iteration (no messy range(len()) needed!)
    OptionNumberAvatars = 0
    for CurrentAvatar in AvailableAvatars:
        if CurrentAvatar.MeetCriteria(TheGlasses, TheHair):
            OptionAvatars.append(CurrentAvatar)
            OptionNumberAvatars = OptionNumberAvatars + 1

EnterChoices()
print("There are ",len(OptionAvatar),"avatars that meet your criteria")
if len(OptionAvatar)> 0 :
    for x in range(len(OptionAvatar)):
        print(OptionAvatar[x].GetName(), "who is", OptionAvatar[x].GetAge(),"years old")

    


