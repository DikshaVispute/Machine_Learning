# Write a single structured Python program that performs:
# 1. Dataset loading
# 2. Data analysis
# 3. Visualization
# 4. Train-test split
# 5. Model training
# 6. Prediction
# 7. Accuracy calculation
# 8. Confusion matrix generation
# 9. Final conclusion
# Your code should include proper comments explaining each step.

import pandas as pd

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay

import matplotlib.pyplot as plt

def main():
    border = "-"*60

    ###############################################################
    # Step 1 : Load the Data
    ###############################################################

    print(border)
    print("Step 1 : Load the Data")
    print(border)

    df = pd.read_csv("student_performance_ml.csv")

    print("Data loaded Successfully...")

    print("First 5 records : ")
    print(df.head())

    ###############################################################
    # Step 2 : Data Analysis
    ###############################################################

    print(border)
    print("Step 2 : Data Analysis")
    print(border)

    print("Shape of the dataset : ",df.shape)
    print("Columns names : ",list(df.columns))

    print("Missing values : ")
    print(df.isnull().sum())

    print("Final Result Distribution : ")
    print(df["FinalResult"].value_counts())

    print("Statistical report : ")
    print(df.describe())

    ###############################################################
    # Step 3 : Data Visualization
    ###############################################################

    print(border)
    print("Step 3 : Data Visualization")
    print(border)

    plt.scatter(
        df["StudyHours"],
        df["PreviousScore"]
    )

    plt.title("StudyHours vs PreviousScore")
    plt.xlabel("Study Hours")
    plt.ylabel("Previous Score")
    plt.grid(True)

    plt.show()

    ###############################################################
    # Step 4 : Splitting of training and testing data
    ###############################################################

    print(border)
    print("Step 4 : Splitting of training and testing data")
    print(border)

    # independent variables
    X = df.drop(columns= ['FinalResult'])

    # dependent variables
    Y = df['FinalResult']

    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size= 0.2, random_state= 42)

    print("Dataset splitting completed")

    print("X shape :", X.shape)
    print("Y shape :", Y.shape)

    print("X_train shape :", X_train.shape)
    print("X_test shape :", X_test.shape)

    print("Y_train shape :", Y_train.shape)
    print("Y_test shape :", Y_test.shape)

    ##############################################################
    # Step 5 : Model Training
    ##############################################################

    print(border)
    print("Step 5 : Model Training")
    print(border)

    model = DecisionTreeClassifier()

    model.fit(X_train, Y_train)

    print("Model trained successfully")

    ##############################################################
    # Step 6 : Prediction
    ##############################################################

    print(border)
    print("Step 6 : Prediction")
    print(border)

    Y_pred = model.predict(X_test)

    print("Actual values :")
    print(Y_test.values)

    print("Predicted values :")
    print(Y_pred)

    ##############################################################
    # Step 7 : Accuracy Calculation
    ##############################################################

    print(border)
    print("Step 7 : Accuracy Calculation")
    print(border)

    accuracy = accuracy_score(Y_test, Y_pred)
    print("Accuracy of the model is : ", accuracy*100,"%")

    ##############################################################
    # Step 8 : Confusion Matrix
    ##############################################################

    print(border)
    print("Step 8 : Confusion Matrix")
    print(border)

    print(confusion_matrix(Y_test, Y_pred))

    ConfusionMatrixDisplay.from_predictions(Y_test, Y_pred)

    plt.title("Confusion matrix")
    plt.show()

    ##############################################################
    # Step 9 : Final Conclusion
    ##############################################################

    print(border)
    print("Step 9 : Final Conclusion")
    print(border)

    print("The Decision Tree model was trained successfully.")
    print("The model was tested using unseen test data.")
    print("The accuracy of the model is :", accuracy * 100, "%")
    print("The confusion matrix shows the correct and incorrect predictions.")

    if accuracy >= 0.8:
        print("Conclusion : The model gives good performance on the given dataset.")
    else:
        print("Conclusion : The model performance can be improved.")

if __name__ == "__main__":
    main()
