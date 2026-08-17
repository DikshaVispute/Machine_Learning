# Train three Decision Tree models with:
# • max_depth = 1
# • max_depth = 3
# • max_depth = None
# Compare their testing accuracies and write your observations.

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

    # Model Creation : max_depth = 1
    model1 = DecisionTreeClassifier(max_depth= 1)
    model1.fit(X_train, Y_train)

    Y_pred1 = model1.predict(X_test)
    accuracy1 = accuracy_score(Y_test, Y_pred1)

    print("Accuracy of the model with max_depth = 1 is : ", accuracy1*100,"%")

    # Model Creation : max_depth = 3
    model2 = DecisionTreeClassifier(max_depth= 3)
    model2.fit(X_train, Y_train)

    Y_pred2 = model2.predict(X_test)
    accuracy2 = accuracy_score(Y_test, Y_pred2)
    
    print("Accuracy of the model with max_depth = 3 is : ", accuracy2*100,"%")

    # Model Creation : max_depth = None
    model3 = DecisionTreeClassifier(max_depth= None)
    model3.fit(X_train, Y_train)

    Y_pred3 = model1.predict(X_test)
    accuracy3 = accuracy_score(Y_test, Y_pred3)
    
    print("Accuracy of the model with max_depth = None is : ", accuracy3*100,"%")

    print("Observation : ")
    print("All of the three models giving 100 % accuracy.")
    print("It probably happening because the dataset contains only 30 records.")

if __name__ == "__main__":
    main()
