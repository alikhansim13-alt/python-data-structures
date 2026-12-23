
arrayData = [10,5,6,7,1,12,13,15,21,8]

value = int(input("enter value : "))
def binarysearch(value):
    global  arrayData
    upper = 9
    lower = 0
    valuefound = False
    notinliist = False

    while valuefound == False and notinliist == False :
        midpoint = int((lower + upper)/2)

        if value == arrayData[midpoint]:
            valuefound = True
            return True
        elif arrayData[midpoint] < value :
            lower = midpoint + 1
        else :
            upper = midpoint - 1

        if lower > upper :
            notinliist = True
            return False


########################################


# Binary search requires the array to be sorted in ascending order
arrayData = [1, 5, 6, 7, 8, 10, 12, 13, 15, 21]

def binarySearch(value):
    global arrayData
    lower = 0
    upper = len(arrayData) - 1
    
    while lower <= upper:
        midpoint = int((lower + upper) / 2)
        
        if arrayData[midpoint] == value:
            return True  # Found the value
        elif arrayData[midpoint] < value:
            lower = midpoint + 1  # Value is in the upper half
        else:
            upper = midpoint - 1  # Value is in the lower half
            
    return False  # Loop finished without finding the value

# --- Main Program ---
search_value = int(input("Enter a value: "))
result = binarySearch(search_value)

if result == True:
    print("value found")
else:
    print("value not found")