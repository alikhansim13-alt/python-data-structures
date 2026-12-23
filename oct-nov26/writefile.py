file=open("eventguest.txt","w")
flag = False
while flag == False :
    flag = True
    name=input("enter guest name : ")
    file.write(name + "\n")
    decision = input("do u wish to add more guests : Y/N ")
    if decision == "N":
        break
    else:
        flag = False

