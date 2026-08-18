# Train model with:
# • max_depth = None
# Calculate:
# • Training accuracy
# • Testing accuracy
# If training accuracy is 100% but testing accuracy is lower, explain why this happens.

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
    model = DecisionTreeClassifier(random_state=42,max_depth=None)

    # Training the model
    model.fit(X_train, Y_train)

    # Training accuracy
    Y_pred_train = model.predict(X_train)

    accuracy1 = accuracy_score(Y_train, Y_pred_train)
    print("Training accuracy : ",accuracy1*100,"%")

    # Testing accuracy
    Y_pred_test = model.predict(X_test)

    accuracy2 = accuracy_score(Y_test, Y_pred_test)
    print("Testing accuracy : ",accuracy2*100,"%")

    if accuracy2 < accuracy1:
        print("Model is overfitted as the training accuracy is higher than testing accuracy.")

if __name__ == "__main__":
    main()
