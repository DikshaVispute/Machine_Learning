# Calculate:
# • Training accuracy
# • Testing accuracy
# Compare both and comment whether the model is overfitting or underfitting.

import pandas as pd

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay

import matplotlib.pyplot as plt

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

    # Training prediction
    Y_pred_train = model.predict(X_train)

    # Testing prediction
    Y_pred_test = model.predict(X_test)

    # Calculate accuracy 
    training_accuracy = accuracy_score(Y_train, Y_pred_train)
    print("Training accuracy of the model is : ", training_accuracy*100,"%")

    testing_accuracy = accuracy_score(Y_test, Y_pred_test)
    print("Testing accuracy of the model is : ", testing_accuracy*100,"%")

    print("Observation : ")
    print("The model having training as well as testing accuracy as 100 %.")
    print("As both the accuracies are same we cannot identify whether there is overfitting or underfitting.")

if __name__ == "__main__":
    main()
