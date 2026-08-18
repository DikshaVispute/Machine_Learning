# Train model using:
# • random_state = 0
# • random_state = 10
# • random_state = 42
# Compare testing accuracy.
# Does the result change?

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
    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size= 0.2, random_state= 0)

    # Model Creation
    model = DecisionTreeClassifier()

    # Training the model
    model.fit(X_train, Y_train)

    # test the model
    y_pred = model.predict(X_test)

    accuracy1 = accuracy_score(Y_test,y_pred)
    print("Accuracy with random state 0 is : ",accuracy1*100,"%")

    ##########################################################################

    # Splitting of training and testing data
    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size= 0.2, random_state= 10)

    # Model Creation
    model = DecisionTreeClassifier()

    # Training the model
    model.fit(X_train, Y_train)

    # test the model
    y_pred = model.predict(X_test)

    accuracy2 = accuracy_score(Y_test,y_pred)
    print("Accuracy with random state 10 is : ",accuracy2*100,"%")

    ##########################################################################

    # Splitting of training and testing data
    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size= 0.2, random_state= 42)

    # Model Creation
    model = DecisionTreeClassifier()

    # Training the model
    model.fit(X_train, Y_train)

    # test the model
    y_pred = model.predict(X_test)

    accuracy3 = accuracy_score(Y_test,y_pred)
    print("Accuracy with random state 42 is : ",accuracy3*100,"%")

    if(accuracy1 == accuracy2 == accuracy3):
        print("All the accuracies are same")
        print("The result does not changes after changing the random state")

    else:
        print("accuracies are different")
        print("The result changes after changing the random state")
            
if __name__ == "__main__":
    main()
