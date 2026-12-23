# two cases 
# base # stopping point of loop to stop repetition of loop
# general case ! jab tak loop chale

# during winding no calculation is done just stack is updated until base case is reached

# during unwinding as base case is reached all data in stack gets popped out from top of stack


# until ground is not made u cannot make calculation as ground is made now we can make all floor and the pop each stack in term of LIFO 


# 3 cases :
# iterative to recursive
# recursive to iterative 
# linear/binary searching using recursive


# Tree traversal intro :

# 3 ways 
# preorder,inorder,postorder [determines place of roots]
# root left right pre 
# left root right inorder
# left right root postorder





############### 


# recursive to iterative


# finding greatest common divisor 

def RecursiveGCD(A,B):
    if B == 0 :
        return A
    else:
        return RecursiveGCD(B,A%B)


print(RecursiveGCD(48,18))


def IterativeGCD(A,B):
    while B != 0 :
        temp = B
        B = A % B
        A = temp
    return A

print(IterativeGCD(48,18))