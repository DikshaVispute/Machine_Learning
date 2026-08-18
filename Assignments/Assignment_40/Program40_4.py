# Create a new DataFrame with details of 5 new students.
# Use the trained model to predict their results.
# Display predictions clearly.

import pandas as pd

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def main():
    df = pd.read_csv("student_performance_ml.csv")

    # Separate dependent and independent variables

    X = df.drop(columns= ['FinalResult'])
    Y = df['FinalResult']

    # Splitting of training and testing data
    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size= 0.2, random_state= 42)

    # Model Creation
    model = DecisionTreeClassifier()

    # Training the model
    model.fit(X_train, Y_train)

    # Testing dataframe
    test_data = pd.DataFrame([
        {
            "StudyHours": 6,
            "Attendance": 85,
            "PreviousScore": 66,
            "AssignmentsCompleted": 7,
            "SleepHours": 7
        },
        {
            "StudyHours": 4,
            "Attendance": 76,
            "PreviousScore": 56,
            "AssignmentsCompleted": 4,
            "SleepHours": 5
        },
        {
            "StudyHours": 7,
            "Attendance": 90,
            "PreviousScore": 89,
            "AssignmentsCompleted": 6,
            "SleepHours": 3
        },
        {
            "StudyHours": 3,
            "Attendance": 45,
            "PreviousScore": 90,
            "AssignmentsCompleted": 7,
            "SleepHours": 8
        },
        {
            "StudyHours": 6,
            "Attendance": 34,
            "PreviousScore": 34,
            "AssignmentsCompleted": 3,
            "SleepHours": 5
        }
    ])

    # test the model
    y_pred = model.predict(test_data)

    print("Predictions for new data : ")

    for i in range(len(test_data)):
        if y_pred[i] == 1:
            result = "Pass"
        else:
            result = "Fail"

        print("Student", i + 1, ":", result)

if __name__ == "__main__":
    main()
