# Decision Tree Visualization
# Use:
# from sklearn.tree import plot_tree
# Visualize the trained decision tree.
# • Which feature appears at the root node?
# • Why do you think that feature was selected first?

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

    plt.figure(figsize=(10, 5))

    plot_tree(
        model,
        feature_names= X.columns,
        class_names= ["Fail","Pass"],
        filled= True
    )

    plt.title("Decision Tree")
    plt.show()

    print("Root feature : Attendance")
    print("Observation : Attendance was selected as the root feature because it provided the best split for separating Pass and Fail students.")
            
if __name__ == "__main__":
    main()
