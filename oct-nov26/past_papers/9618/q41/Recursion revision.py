# writing pseudocode into iterative code

def IterativeCalculation(Number):
    Total = 0
    ToFind = Number

    while Number != 0 :
        if ToFind % Number == 0 :
            Total = Total + Number
        Number = Number - 1
    return Total

result=IterativeCalculation(10)
print("Value is ",result)

# although they gave us recursive code we had to fill in but wait lets make it

def Recursive(Number,ToFind):
    if Number == 0 :
        return 0
    elif ToFind % Number == 0 :
        return Number + Recursive(Number - 1 , ToFind)
    else:
        return Recursive(Number-1,ToFind)

print(Recursive(10,10))