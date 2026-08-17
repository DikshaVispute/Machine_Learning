# Use the trained model to predict result for a student with:
# StudyHours = 6
# Attendance = 85
# PreviousScore = 66
# AssignmentsCompleted = 7
# SleepHours = 7
# Will the student Pass or Fail?

import pandas as pd

from sklearn.tree import DecisionTreeClassifier

def main():
    df = pd.read_csv("student_performance_ml.csv")

    # Separate dependent and independent variables

    X = df.drop(columns= ['FinalResult'])
    Y = df['FinalResult']

    # Model Creation
    model = DecisionTreeClassifier()

    # Training the model
    model.fit(X, Y)

    # Testing
    test_data = pd.DataFrame([{
        "StudyHours" : 6,
        "Attendance" : 85,
        "PreviousScore" : 66,
        "AssignmentsCompleted" : 7,
        "SleepHours" : 7
    }])

    Y_pred = model.predict(test_data)

    if Y_pred[0] == 1:
        print("Student will pass")
    else:
        print("Student will Fail")

if __name__ == "__main__":
    main()
