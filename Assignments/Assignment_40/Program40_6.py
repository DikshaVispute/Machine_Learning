# Identify students where:
# y_test != y_pred
# • Display those rows.
# • How many students were misclassified?
# • What common pattern do you observe?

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

    wrong = 0

    for i in range(len(y_pred)):
        if Y_test.iloc[i] != y_pred[i]:
            print("Student Data :")
            print(X_test.iloc[i])

            print("Actual result : ",Y_test.iloc[i])
            print("Predicted result : ",y_pred[i])

            wrong = wrong + 1

    if(wrong == 0):
        print("All predictions are correct")
    else:
        print(f"{wrong} number of students are misclassified")
        
if __name__ == "__main__":
    main()
