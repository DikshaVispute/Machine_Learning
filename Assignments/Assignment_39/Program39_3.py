# Calculate model accuracy using accuracy_score.
# Display the result in percentage format.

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

    # Testing
    Y_pred = model.predict(X_test)

    for actual, predicted in zip(Y_test, Y_pred):
        print("Predicted value:",predicted,"Actual value :",actual)

    # Calculate accuracy score

    accuracy = accuracy_score(Y_test, Y_pred)
    print("Accuracy of the model is : ", accuracy*100,"%")

if __name__ == "__main__":
    main()
