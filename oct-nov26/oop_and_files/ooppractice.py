# Q5
class ExamResult():
    # PRIVATE StudentID : STRING
    # PRIVATE Subject : STRING
    # PRIVATE Score : INTEGER
    # PRIVATE GradeLetter : STRING

    def __init__(self,StudentID,Subject):
        self._StudentID = StudentID
        self._Subject = Subject
        self._Score = 0
        self._GradeLetter = ""

    def GetStudentID(self):
        return self._StudentID
    def GetSubject(self):
        return self._Subject

    def GetScore(self):
        return self._Score
    def GetGradeLetter(self):
        return self._GradeLetter

    def SetScore(self,NewScore):
        if NewScore >= 0 and NewScore <=100 :
            self._Score = NewScore
            return True
        else :
            return False

    def CalculateGrade(self):
        if self._Score >=90 and self._Score <=100 :
            self._GradeLetter = "A*"

        elif self._Score >=80 and self._Score <=89 :
            self._GradeLetter = "A"

        elif self._Score >=70 and self._Score <=79 :
            self._GradeLetter = "B"

        elif self._Score >=60 and self._Score <=69 :
            self._GradeLetter = "C"

        elif self._Score >=50 and self._Score <=59 :
            self._GradeLetter = "D"

        else  :
            self._GradeLetter = "U"

ID = input("Enter Student ID : ")
Subject = input("Enter Subject : ")
Studentdetail = ExamResult(ID,Subject)
score=int(input("Enter score : "))
result = Studentdetail.SetScore(score)
while result == False :
    score=int(input("Enter score : "))



Studentdetail.CalculateGrade()
print("Student ID : ",Studentdetail.GetStudentID())
print( "Subject is : ",Studentdetail.GetSubject())
print("Score obtained is : ",Studentdetail.GetScore())    
print("Grade is  : ",Studentdetail.GetGradeLetter())