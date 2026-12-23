class Vehicle:
    # PRIVATE ID : STRING
    # PRIVATE MaxSpeed : INTEGER
    # PRIVATE CurrentSpeed : INTEGER
    # PRIVATE Increase Amount : INTEGER
    # PRIVATE HorizontalPosition : INTEGER

    def __init__(self,ID,maxspeed,IncreaseAmount) :
        self._ID = ID
        self._maxspeed = maxspeed
        self._currentspeed = 0
        self._IncreaseAmount = IncreaseAmount
        self._HorizontalPosition = 0                   ### part a done 5 marks

    def GetCurrentSpeed(self):
        return self._currentspeed

    def GetIncreaseAmount(self):
        return self._IncreaseAmount

    def GetHorizontalPosition(self):
        return self._HorizontalPosition

    def GetMaxspeed(self):
        return self._maxspeed               ### 3 marks for getters


    def SetCurrentSpeed(self,newspeed):
        self._currentspeed = newspeed

    def SetHorizontalPosition(self,newposition):
        self._HorizontalPosition =  newposition   #### 3 marks for setter


    def IncreaseSpeed(self):
        self._currentspeed = self._currentspeed + self._IncreaseAmount
        
        if self._currentspeed > self._maxspeed :
            self._currentspeed = self._maxspeed
        
        self._HorizontalPosition = self._HorizontalPosition + self._currentspeed # part a done of 14 markss

    def output(self):
        print("horizontal position is ",self._HorizontalPosition)
        print("current speed of car is ",self._currentspeed)


# part b 

    # inherits class
class Helicopter(Vehicle):
    # PRIVATE VerticalPosition : INTEGER
    # PRIVATE VerticalChange : INTEGER
    # PRIVATE MaxHeight : INTEGER

    def __init__(self,ID,maxspeed,IncreaseAmount,VerticalChange,MaxHeight):
        super().__init__(ID,maxspeed,IncreaseAmount)
        self._VerticalChange = VerticalChange
        self._MaxHeight = MaxHeight
        self._VerticalPosition = 0

    def GetVerticalPosition(self):
        return self._VerticalPosition

    def IncreaseSpeed(self):
        self._VerticalPosition = self._VerticalPosition + self._VerticalChange
                
        if self._VerticalPosition > self._MaxHeight :
            self._VerticalPosition = self._MaxHeight

        # calling 
        super().IncreaseSpeed()


    ### c part outputting three variables

    def output(self):
        super().output()
        print("Vertial Position is ",self._VerticalPosition)


    # Main Program 

car =Vehicle("Tiger",100,20)
newhelicopter = Helicopter("Lion",350,40,3,100)

car.IncreaseSpeed()
car.IncreaseSpeed()
car.output()

newhelicopter.IncreaseSpeed()
newhelicopter.IncreaseSpeed()
newhelicopter.output()