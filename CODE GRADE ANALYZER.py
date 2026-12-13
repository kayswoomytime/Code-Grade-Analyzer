#Name: Kason Bui
#Assignment: Code Grade Analyzer
#Reflection:
#   I like the complexity and amount of work and sections for different parts
#   I struggled with looping mostly
#   I dropped the lowest grade using a boolean value and calculates it by using values but the dropped value
#   Learned to loop and break, exit(), true/false statement

sNameKB = input("Enter your name: ")

iScore1KB = int(input("Test 1: "))
iScore2KB = int(input("Test 2: "))
iScore3KB = int(input("Test 3: "))
iScore4KB = int(input("Test 4: "))

testResultKB = 0

bDropScoreKB = input("Drop lowest score? y/n ")

#Loops until it gets a valid answer to drop score

while bDropScoreKB == "y" or "Y" or "n" or "N":
    if bDropScoreKB == ("y" or "Y"):
        bDropScoreKB = "true"
        break
    elif bDropScoreKB == ("n" or "N"):
        bDropScoreKB = "false"
        break
    else:
        bDropScoreKB = input("Enter only in y/n ")

#If a test score is <= 0, breaks, other than that it continues

while iScore1KB <= 0 or iScore2KB <= 0 or iScore3KB <= 0 or iScore4KB <= 0:
    print("A score must be greater than 0")
    exit()

#Calculates score with seperate calculations for each solution

if bDropScoreKB == "false":
    testResultKB = (iScore1KB + iScore2KB + iScore3KB + iScore4KB)/4

while bDropScoreKB == "true":
    if iScore1KB <= (iScore2KB or iScore3KB or iScore4KB):
        testResultKB = (iScore2KB + iScore3KB + iScore4KB)/3
        break
    elif iScore2KB <= (iScore1KB or iScore3KB or iScore4KB):
        testResultKB = (iScore1KB + iScore3KB + iScore4KB)/3
        break
    elif iScore3KB <= (iScore1KB or iScore2KB or iScore4KB):
        testResultKB = (iScore1KB + iScore2KB + iScore4KB)/3
        break
    elif iScore4KB <= (iScore1KB or iScore2KB or iScore3KB):
        testResultKB = (iScore1KB + iScoreKB2 + iScore3KB)/3
        break

#Determines grade based on average score

if testResultKB < 60:
    sGradeKB = "F"
    #F
elif testResultKB < 64:
    sGradeKB = "D-"
    #D-
elif testResultKB < 67:
    sGradeKB = "D"
    #D
elif testResultKB < 70:
    sGradeKB = "D+"
    #D+
elif testResultKB < 74:
    sGradeKB = "C-"
    #C-
elif testResultKB < 77:
    sGradeKB = "C"
    #C
elif testResultKB < 80:
    sGradeKB = "C+"
    #C+
elif testResultKB < 84:
    sGradeKB = "B-"
    #B-
elif testResultKB < 87:
    sGradeKB = "B"
    #B
elif testResultKB < 90:
    sGradeKB = "B+"
    #B+
elif testResultKB < 94:
    sGradeKB = "A-"
    #A-
elif testResultKB < 97:
    sGradeKB = "A"
    #A
else:
    sGradeKB = "A+"
    #A+

#Prints final statment and message of user, score, and grade

print(f'{sNameKB}, Your average is: {testResultKB:.1f} and your grade is:, {sGradeKB}!')

