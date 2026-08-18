# Remove the column SleepHours from the dataset.
# • Train the model again.
# • Compare new accuracy with previous accuracy.
# • Does removing this feature affect performance?

import pandas as pd

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def main():
    df = pd.read_csv("student_performance_ml.csv")

    # Separate dependent and independent variables

    X1 = df.drop(columns= ['FinalResult'])
    Y = df['FinalResult']

    # Splitting of training and testing data
    X_train1, X_test1, Y_train1, Y_test1 = train_test_split(X1, Y, test_size= 0.2, random_state= 42)

    # Model Creation
    model1 = DecisionTreeClassifier()

    # Training the model
    model1.fit(X_train1, Y_train1)

    # test the model
    y_pred1 = model1.predict(X_test1)

    accuracy1 = accuracy_score(Y_test1, y_pred1)
    print("Accuracy before dropping column 'SleepHours' : ",accuracy1*100)

    ###################################################################

    X2 = df.drop(columns= ['FinalResult','SleepHours'])

    # Splitting of training and testing data
    X_train2, X_test2, Y_train2, Y_test2 = train_test_split(X2, Y, test_size= 0.2, random_state= 42)

    # Model Creation
    model2 = DecisionTreeClassifier()

    # Training the model
    model2.fit(X_train2, Y_train2)

    # test the model
    y_pred2 = model2.predict(X_test2)

    accuracy2 = accuracy_score(Y_test2, y_pred2)
    print("Accuracy after dropping column 'SleepHours' : ",accuracy2*100)

    print("Observation :")
    print("The accuracy before and after removing the column is same.")
    print("Therefore removing the feature 'SleepHours' does not affect the model performance.")

if __name__ == "__main__":
    main()
