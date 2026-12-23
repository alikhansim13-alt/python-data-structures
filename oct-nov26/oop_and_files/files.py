file=open("random_numbers.txt","r")
lines= file.readlines()


# reading single lines now 

for i in range(len(lines)):
    print(lines[i].strip() + " " + "is the current number on file" )

file.close()


# reading lines done now writing

# making a new file with only odd numbers 

oddfile=open("oddnumbers.txt","w")
actualfile=open("random_numbers.txt","r")

lines=actualfile.readlines()

for i in range(len(lines)):
    num=int(lines[i].strip())

    if num % 2 !=0 :
        oddfile.write(str(num) + "\n")

oddfile.close()
actualfile.close()

print("succesfully number entered")



## score addition

file=open("random_numbers.txt","r")
lines=file.readlines()
sum= 0

for i in range(len(lines)):
        sum= sum + int(lines[i]) # use strip to remove white space

print(sum)



# wot if it had both score and another character

# see in txt which line does have numbers and syntax that like that


sum = 0

lines = file.readlines()
file.close()

for i in range(len(lines)):
    cleaned_line = lines[i].strip()
    
    # Check if the line is actually a number before adding it!
    if cleaned_line.isdigit():
        sum = sum + int(cleaned_line)

print("Safe total sum:", sum)


file=open("random_numbers.txt","r")
lines=file.readlines()
file.close()

arraydata=[[""] * 2 for i in range(len(lines))]

file=open("random_numbers","r")
for i in range(len(lines)):
    score=lines[i].strip()
    if score.isdigit():
        arraydata[i] = score

print(arraydata)