# Record data type is a class
# Aik chath tale bohot se log of diff types in coding words
# Under an variable many group value with different data type
# In array u intialise an value like array[i] but for record there are many variables
# so u use dot notation name of the record.variable u need to access e.g node.Data

# A bit of oop related stuff
# using self.Data is a public attirbutes can access outside class using dot my_node.Data=()
# using self.__Data is a private attribute which can be modified only using setter when meet condition
# Class ( Name of Class) user defined data type for following sub variable inside this class name 


class SaleData :
    # PUBLIC ID : STRING
    # PUBLIC Numberofitems : INTEGER
    def __init__(self,IDP,NumberofitemsP):
        self.ID = IDP
        self.Numerofitems = NumberofitemsP


# Record data type is a class
# Aik chath tale bohot se log of diff types in coding words
# Under an variable many group value with different data type
# In array u intialise an value like array[i] but for record there are many variables
# so u use dot notation name of the record.variable u need to access e.g node.Data

# A bit of oop related stuff
# using self.Data is a public attirbutes can access outside class using dot my_node.Data=()
# using self.__Data is a private attribute which can be modified only using setter when meet condition
# Class ( Name of Class) user defined data type for following sub variable inside this class name 

class Book :
    # PUBLIC ISBN : INTEGER
    # PUBLIC BookName : STRING
    # PUBLIC AuthorName : STRING

    def __init__(self,ISBNP,BookNameP,AuthorNameP):
        self.ISBN = ISBNP
        self.BookName = BookNameP
        self.AuthorName = AuthorNameP

Managers=[None]*5

for i in range(0,5):
    isbn_input =int(input("Enter ISBN Number :"))
    BookName_input= input("Enter BookName : ")
    AuthorName_input=input("Enter AuthorName : ")

    Managers[i]=Book(isbn_input,BookName_input,AuthorName_input)

for i in range(0, 5):
    print(Managers[i].ISBN, Managers[i].BookName, Managers[i].AuthorName)
