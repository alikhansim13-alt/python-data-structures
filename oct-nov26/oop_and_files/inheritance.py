import datetime
class Character():
    # PRIVATE CharacterName : STRING
    # PRIVATE DateofBirth : DATE
    # PRIVATE Intelligence : REAL
    # PRIVATE Speed : INTEGER 

    def __init__(self,CharacterName,DateofBirth,Intelligence,Speed):
        self._DateofBirth = DateofBirth
        self._CharacterName = CharacterName
        self._Intelligence = Intelligence
        self._Speed = Speed

    def SetIntelligence(self,value):
        self._Intelligence = value

    def GetIntelligence(self):
        return self._Intelligence

    def GetName(self):
        return self._CharacterName

    def ReturnAge(self):
        age= 2023 - self._DateofBirth.year
        return(age)
    

    def Learn(self,):
        incvalue = self._Intelligence * 0.1
        self._Intelligence = self._Intelligence + incvalue

FirstCharacter=Character("Royal",datetime.date(2019,1,1),70,30)

FirstCharacter.Learn()
name = FirstCharacter.GetName()
Intel = FirstCharacter.GetIntelligence()
age = FirstCharacter.ReturnAge()
print(name," is ",age, "years old and his intelligence is",Intel )