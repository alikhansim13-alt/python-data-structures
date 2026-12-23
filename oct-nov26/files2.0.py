
file=open("random_students_and_marks.txt","r")
lines=file.readlines()
file.close()

arraydata=[[""] * 2 for i in range(len(lines))]

file=open("random_students_and_marks.txt","r")
for i in range(len(lines)):
    score=lines[i].strip()
    arraydata[i][0]= str(score)
    arraydata[i][1]=str(score)

print(arraydata)




########
file = open("random_students_and_marks.txt", "r")
lines = file.readlines()
file.close()

# Create a 2D array sized for the number of students (total lines divided by 2)
num_students = len(lines) // 2
arraydata = [["", ""] for i in range(num_students)]

row = 0
# Step by 2 to grab the name and score pair together
for i in range(0, len(lines), 2):
    name = lines[i].strip()
    score = lines[i + 1].strip()
    
    arraydata[row][0] = name        # Column 0: Name
    arraydata[row][1] = int(score)  # Column 1: Marks (converted to integer)
    row = row + 1

print(arraydata)






file=open("random_students_and_marks.txt","r")

arraydata=[[""]* 2 for i in range(10)]

for i in range(10) :
    arraydata[i][0]= file.readline().strip()
    arraydata[i][1] = file.readline().strip()

print(arraydata)




















