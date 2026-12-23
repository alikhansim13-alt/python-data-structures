# oop question 
class Bird():
    # PRIVATE DistancePerHour : REAL
    # PRIVATE Species : STRING
    # PRIVATE XPosition : REAL
    # PRIVATE YPosiiton : REAL


    def __init__(self,DperHourp,Speciesp):
        self._DistancePerHour = DperHourp
        self._Species = Speciesp
        self._XPosition = 500.0
        self._YPosition = 500.0

    def GetPostion(self):
        return ("X = ",str(self._XPosition),"& Y = ",str(self._YPosition))

    def GetSpecies(self):
        return self._Species

    def Move(self,direction,nummin):
        distancetravel = (self._DistancePerHour //60) * (nummin)
        if direction.upper() == "N" :
            self._YPosition = self._YPosition + distancetravel
        elif direction.upper() == "S" :
            self._YPosition = self._YPosition - distancetravel
        elif direction.upper() == "E" :
            self._XPosition = self._XPosition + distancetravel
        else :
            self._XPosition = self._XPosition - distancetravel

        
        
# DECLARE Bird1,Bird2 OF TYPE Bird        


Bird1=Bird(71.0,"Cockatiel")
Bird2=Bird(56.0,"Macaw")

print("Two species : ",Bird1.GetSpecies(),Bird2.GetSpecies()," current position",Bird1.GetPostion())
choice = input("Select one bird : Bird1/Bird2 : ")
direction = input("Enter direction bird travelling : N/S/E/W :")
timetaken= int(input("enter time to nearest min : "))

if choice == "Bird1" :
    Bird1.Move(direction,timetaken)
    print(Bird1.GetPostion())
else:
    Bird2.Move(direction,timetaken)
    print(Bird2.GetPostion())