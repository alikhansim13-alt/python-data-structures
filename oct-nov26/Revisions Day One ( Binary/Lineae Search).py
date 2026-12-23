# Maheya tere pyaar vich !!!!

# Linear Searching

#2a)
# DECLARE arrayData : ARRAY[0:9] OF INTEGER
arrayData = [10,5,6,7,1,12,13,15,21,8] # declare 1d array global plus initialise 

#2b)

def linearSearch(valuetobefound):
    global arrayData
    for i in range(0,len(arrayData)): # use only len more efficient 
        if arrayData[i] == valuetobefound :
            return True
    return False

# 2bii)
valuetobefound=int(input("Enter a value : "))
result=linearSearch(valuetobefound)

if result == True :
    print("value found")
else:
    print("value not found")



# binary searching 

# three cases mid,lower,upper
