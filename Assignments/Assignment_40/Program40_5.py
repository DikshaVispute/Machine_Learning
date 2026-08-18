# Without using accuracy_score, manually calculate accuracy:
# Verify whether it matches sklearn accuracy.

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

    correct = 0

    for i in range(len(Y_test)):
        if Y_test.iloc[i] == y_pred[i]:
            correct = correct + 1

    manual_accuracy = (correct / len(Y_test))
    print("Manual accuracy is : ",manual_accuracy)

    accuracy = accuracy_score(Y_test,y_pred)
    print("sklearn accuracy is : ",accuracy)

    if(accuracy == manual_accuracy):
        print("manual accuracy and sklearn accuracy is same")
    else:
        print("Both the accuracies are different")

if __name__ == "__main__":
    main()
