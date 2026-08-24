# Global is used to address a variable outside function to be accesed by it inside the function
# Local : any value/variable inside the functions

# to modify a global variable we write global but to declare we write inside comments only 


# Arrays main global declare krna sirf dikhana hota hai examiner ko baqi usko na karo ya karo farq nhi parta 


number = 0

def value():
    global number
    number = input("Enter number:")

value()
print(number)