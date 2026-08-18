# After training the Decision Tree model, use:
# model.feature_importances_
# • Display importance score of each feature.
# • Which feature contributes the most in predicting FinalResult?
# • Which feature contributes the least?

import pandas as pd

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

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

    # Get feature importance

    importance = model.feature_importances_

    print("Feature importance : ")

    for i in range(len(X.columns)):
        print(X.columns[i], ":" f"{importance[i]:.6f}")

    most_imp = X.columns[importance.argmax()]
    least_imp = X.columns[importance.argmin()]

    print("Most important feature : ",most_imp)
    print("Least important feature : ",least_imp)

if __name__ == "__main__":
    main()
