# Use KNN to predict whether a student passes or fails based on study hours and attendance.
# Tasks
# 1. Accept input from user:
# ◦ Study hours
# ◦ Attendance percentage
# 2. Apply KNN algorithm
# 3. Predict whether the student Passes or Fails
# Input Example
# Enter Study Hours: 4
# Enter Attendance: 70
# Expected Output
# Predicted Result: Pass

import math 

def EUCDistance(P1, P2):
    Distance = math.sqrt((P1['StudyHours'] - P2['StudyHours'])**2 + (P1['Attendance'] - P2['Attendance'])**2)
    return Distance

def KNNClassifier(k = 3):
    border = "-"*50

    print(border)
    print("Marvellous KNN Classifier")
    print(border)

    Data = [
        {'StudyHours' : 2, 'Attendance' : 60, 'Result' : 'Fail'},
        {'StudyHours' : 5, 'Attendance' : 80, 'Result' : 'Pass'},
        {'StudyHours' : 6, 'Attendance' : 85, 'Result' : 'Pass'},
        {'StudyHours' : 1, 'Attendance' : 50, 'Result' : 'Fail'}
    ]

    for i in Data:
        print(i)

    print(border)

    print("Enter StudyHours and Attendance of student to predict the result :")
    x = float(input("StudyHours : "))
    y = float(input("Attendance : "))

    print(border)

    new = {'StudyHours' : x, 'Attendance' : y}

    for d in Data:
        d['Distance'] = EUCDistance(d,new)

    sorted_data = sorted(Data, key= lambda item : item['Distance'])

    nearest = sorted_data[:k]
    
    print("Nearest neighours are : ")
    for d in nearest:
        print(d)

    print(border)

    votes = {}
    
    for n in nearest:
        Result = n['Result']
        votes[Result] = votes.get(Result, 0) + 1

    iMax = 0
    Name = ""

    for d in votes:
        if(votes[d] > iMax):
            iMax = votes[d]
            Name = d

    print(border)
    print("Predicted Result : ",Name)
    print(border)

def main():
    KNNClassifier()

if __name__ == "__main__":
    main()