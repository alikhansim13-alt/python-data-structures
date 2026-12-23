# think linked list a card box u have many cards 
# Each Card: Node
# On it number : Data
# with a small number written on it : Pointer for next node address
# node next address is : Index

# when finding a node 
# always use global for start pointer,data needs to be fetch or compared and pointer array 
# and a local variable current 
# after that initialize current to start pointer to start the find node function
# if it is found true return value or true
# else initialize same current value to next current value by doing


# current=Pointer[current] ## COUNTER PEHLI DFA MAIN Pointer Hai check krte waqt bhi index aur uske baad pointer bhi
# and outside it return -1 if it is not found in whole code
# use while loop not for as u dont know when desired node is found


# DECLARE EVERY VARIABLE BEFORE 
Data = ["Alpha", "Bravo", "Charlie", "Delta", "Echo"]
Pointer = [1, 2, 3, 4, -1]
StartPointer = 0

def search_node(item_to_find):
    global StartPointer, Data, Pointer
    
    current = StartPointer
    
    while current != -1:
        if Data[current] == item_to_find:
            return current  # Target found: return array index
            
        current = Pointer[current]  # Fetch next node address
        
    return -1  # Target not found in the list