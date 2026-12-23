# class within a class

# mostly comes with arrays 
# one inside another 

class Card():
    # PRIVATE Number : INTEGER
    # PRIVATE Colour : STRING

    def __init__(self,Number,Colour):
        self._Number = Number
        self._Colour = Colour   # 5 marks for this 

    def GetNumber(self):
        return self._Number

    def GetColour(self):
        return self._Colour     # 3 marks for this


# main program to declare of type card 
R1=Card(1,"red")
R2=Card(2,"red")
R3=Card(3,"red")
R4=Card(4,"red")
R5=Card(5,"red")

B1=Card(1,"blue")
B2=Card(2,"blue")
B3=Card(3,"blue")
B4=Card(4,"blue")
B5=Card(5,"blue")

Y1=Card(1,"yellow")
Y2=Card(2,"yellow")
Y3=Card(3,"yellow")
Y4=Card(4,"yellow")
Y5=Card(5,"yellow")


class Hand():
    # PRIVATE FirstCard : INTEGER
    # PRIVATE NumberCards : INTEGER
    # DECLARE Cards : ARRAY[0:9] OF Card

    def __init__(self,Card1,Card2,Card3,Card4,Card5):
        self._FirstCard = 0
        self.NumberCards = 5
        self._Cards = []
        self._Cards.append(Card1)
        self._Cards.append(Card2)
        self._Cards.append(Card3)
        self._Cards.append(Card4)
        self._Cards.append(Card5)

        # 6 marker

    def GetCard(self,index):
        tempcard=self._Cards[index]
        return tempcard

    
Player1=Hand(R1,R2,R3,R4,Y1)
Player2=Hand(Y2,Y3,Y4,Y5,B1)

score = 0 
def CalculateValue(HandObject) :
    global score
    for index in range(5):
        HandCard=HandObject.GetCard(index)
        color=HandCard.GetColour()
        number=HandCard.GetNumber()

        if color == "red" :
            score = score + 5
        elif color == "blue":
            score = score + 10
        else :
            score = score + 15

        score = score + number
    return score


Player1Score = CalculateValue(Player1)
Player2Score = CalculateValue(Player2)

if Player1Score > Player2Score :
    print("Player 1 wins")
elif Player2Score > Player1Score :
    print("Player 2 wins")
else:
    print("Draw")