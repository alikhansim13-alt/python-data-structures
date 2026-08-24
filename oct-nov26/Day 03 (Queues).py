# QUEUE main 2 pointers use hote hai with ideology of FIFO 
# POINTER 1 : HEAD POINTER used to remove items
# POINTER 2 : TAIL POINTER used to add items

# We use ENQUEUE to add item and DEQUEUE to remove item

# initialise head pointer and tail pointer to -1
# on first try increment both tail pointer and head pointer and store item(value)
# subsquently pehle wle ke baad usi trah pehle increment phir queuedata[tailpointer]
# jab dequeue ki bari aye toh pehle value read aur phir head pointer increment 

# Jab ap condition meet kro of tail pointer to be greater than array size else main usi waqt
# Headpointer initialise krdo to 0 
# For dequeue on first condition if Head pointer == -1 first try main hi head pointer ==0 so x 
# or Head Pointer > Tail Pointer
#iske baad if u want to reset use same condition of Line 15 and reset both pointer to -1

# YEH UPER WALI PHILOSOPHY LINEAR QUEUE KI HAIIIII------------------------------------

