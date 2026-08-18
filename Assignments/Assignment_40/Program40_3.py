# Train the model using only:
# • StudyHours
# • Attendance
# Compare the accuracy with the full-feature model.
# Is the model still performing well?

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

    # test the model
    y_pred = model.predict(X_test)

    accuracy1 = accuracy_score(Y_test, y_pred)
    print("Accuracy with all features : ",accuracy1*100,"%")

    X = df.drop(columns=['PreviousScore','AssignmentsCompleted','SleepHours','FinalResult'])

    # Splitting of training and testing data
    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size= 0.2, random_state= 42)

    # Training the model
    model.fit(X_train, Y_train)

    # test the model
    y_pred = model.predict(X_test)

    accuracy2 = accuracy_score(Y_test, y_pred)
    print("Accuracy with 'StudyHours' and 'Attendance' : ",accuracy2*100,"%")

    print("Observation :")

    if(accuracy1 == accuracy2):
        print("The accuracy before and after removing the column is same.")
        print("Therefore removing the features does not affect the model performance.")
        print("The data set is only of 30 records therefore its not affecting the result.")
    elif(accuracy2 < accuracy1):
        print("The accuracy decreased after using only StudyHours and Attendance.")
        print("Therefore, the removed features were useful for prediction.")
    else:
        print("The accuracy increased after using only StudyHours and Attendance.")

if __name__ == "__main__":
    main()
