
# DECLARE Jobs : ARRAY[0:99,0:1] OF INTEGER # 100 ROW AND 2 COLUMN
# DECLARE NumberofJobs : INTEGER
global Jobs
global NumberofJobs

Jobs = []
def Initialise():
    global Jobs
    global NumberofJobs
    for i in range(100):
        Jobs.append([-1,-1])

    NumberofJobs = 0
    print(Jobs)


Initialise()


def AddJob(JobNumber,Priority):
    global Jobs
    global NumberofJobs
    if NumberofJobs < 100 :
        Jobs[NumberofJobs][0] = JobNumber
        Jobs [NumberofJobs][1] = Priority
        NumberofJobs = NumberofJobs + 1
        print("Success")
    else:
        print("Not successfull")
        

Initialise()
AddJob(12,10)
AddJob(526,9)
AddJob(33,8)
AddJob(12,9)
AddJob(78,1)


