# Create a new column:
# PerformanceIndex = (StudyHours * 2) + Attendance
# Train the model including this new feature.
# Does accuracy improve?

import pandas as pd

from sklearn.tree import DecisionTreeClassifier,plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

import  matplotlib.pyplot as plt

def main():
    df = pd.read_csv("student_performance_ml.csv")

    # Separate dependent and independent variables

    X = df.drop(columns= ['FinalResult'])
    Y = df['FinalResult']

    # Splitting of training and testing data
    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size= 0.2, random_state= 42)

    # Model Creation
    model = DecisionTreeClassifier(random_state=42)

    # Training the model
    model.fit(X_train, Y_train)

    # Testing 
    Y_pred = model.predict(X_test)

    accuracy1 = accuracy_score(Y_test, Y_pred)
    print("Accuracy before adding new column : ",accuracy1*100,"%")

    ################################################################
    # Create new feature
    ################################################################

    df["PerformanceIndex"] = (
        (df["StudyHours"] * 2) + df["Attendance"]
    )

    print("New column PerformanceIndex created successfully")
    print(df.head())

    X = df.drop(columns=["FinalResult"])
    Y = df["FinalResult"]

    X_train, X_test, Y_train, Y_test = train_test_split(
        X,
        Y,
        test_size=0.2,
        random_state=42
    )

    # Train the model again
    model.fit(X_train, Y_train)

    # Prediction
    Y_pred = model.predict(X_test)

    # Accuracy after adding new feature
    accuracy2 = accuracy_score(Y_test, Y_pred)

    print("Accuracy after adding PerformanceIndex :",accuracy2 * 100, "%")

    ##############################################################
    # Compare accuracy
    ##############################################################

    if accuracy2 > accuracy1:
        print("Accuracy improved after adding PerformanceIndex.")

    elif accuracy2 < accuracy1:
        print("Accuracy decreased after adding PerformanceIndex.")

    else:
        print("Accuracy remained the same after adding PerformanceIndex.")

if __name__ == "__main__":
    main()
