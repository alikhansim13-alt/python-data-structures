# Q1 :
# DECLARE TheData : ARRAY[0:9] OF STRING
TheData =["laptop","tablet","printer","computer","processor","monitor","memory","cable","touchscreen"]

def FindLongestShortest(TheData):
    Longest = TheData[0]
    Shortest = TheData[0]
    for x in range(9):
        if len(Longest) < len(TheData[x]):
            Longest = TheData[x]

        if len(Shortest) > len(TheData[x]):
            Shortest = TheData[x]

    print(Longest)
    print(Shortest)





FindLongestShortest(TheData)