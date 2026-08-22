############################################################
# Required imports
############################################################

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import accuracy_score, confusion_matrix

def BreastCancerPredictor():
    border = "-"*50

    ############################################################
    # Step 1 : Load the Data
    ############################################################

    print(border)
    print("Step 1 : Load the Data")
    print(border)

    data = load_breast_cancer()
    df = pd.DataFrame(data.data, columns=data.feature_names)
    df['target'] = data.target

    print("Data loaded Successfully")
    print("First 5 records : ")
    print(df.head())
    print(border)

    ############################################################
    # Step 2 : Data preprocessing
    ############################################################

    print(border)
    print("Step 2 : Data preprocessing")
    print(border)

    print("Shape of dataset : ",df.shape)
    print("Coliumns : ",list(df.columns))
    print(border)

    print("Missing values : ")
    print(df.isnull().sum())
    print(border)

    print("Duplicate records : ")
    print(df.duplicated().sum())
    print(border)

    df = df.drop_duplicates()
    print("Shape of dataset after dropping duplicate : ",df.shape)
    print("target column Distribution : ",df['target'].value_counts())
    print(border)

    print("Statistical report : ")
    print(df.describe())
    print(border)

    # separate dependent and independet variables
    X = df.drop(columns= ['target'])
    Y = df['target']

    print("shape of features : ",X.shape)
    print("Shape of label : ",Y.shape)
    print(border)

    # splitting data for training and testing
    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size= 0.2, random_state= 42)

    print("X_train : ",X_train.shape)
    print("X_test : ",X_test.shape)
    print("Y_train : ",Y_train.shape)
    print("Y_test : ",Y_test.shape)
    print(border)

    ############################################################
    # Step 3 : Model Building
    ############################################################

    print(border)
    print("Step 3 : Model Building")
    print(border)

    # Model creation 
    model = LogisticRegression(max_iter=10000)

    # Train the model 
    model = model.fit(X_train, Y_train)
    print("Model built and trained successfully")
    print(border)

    ############################################################
    # Step 4 : Evaluate the Model
    ############################################################

    print(border)
    print("Step 4 : Evaluate the Model")
    print(border)

    Y_pred = model.predict(X_test)

    accuracy = accuracy_score(Y_test, Y_pred)
    print("Accuracy of the model is : ",accuracy*100,"%")
    print(border)

    print("Confusion matrix : ")
    print(confusion_matrix(Y_test, Y_pred))
    print(border)

def main():
    BreastCancerPredictor()

if __name__ == "__main__":
    main()
