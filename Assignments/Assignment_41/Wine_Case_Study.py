##############################################################
# Machine Learning Application
##############################################################

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

def Classifier(Datapath):
    border = "-"*50
    
    ##############################################################
    # Step 1 : Load the Data
    ##############################################################

    print(border)
    print("Step 1 : Load the Data")
    print(border)

    df = pd.read_csv(Datapath)

    print("Data loaded successfully")

    print("First 5 records : ")
    print(df.head())

    ##############################################################
    # Step 2 : Clean, Prepare and Manipulate data
    ##############################################################

    # Data Analysis and Cleaning

    print(border)
    print("Step 2 : Clean, Prepare and Manipulate data")
    print(border)

    print("Shape of the dataset :",df.shape)
    print("Total records : ",df.shape[0])
    print("Total columns: ",df.shape[1])

    print(border)

    print("Missing values : ")
    print(df.isnull().sum())

    print(border)

    print("Features of datasets : ",list(df.columns))

    print("Dataset Statistics : ")
    print(df.describe())

    print(border)

    # Data Preparation and manipulation
    # Separate dependent and independent variables

    X = df.drop(columns=['Class'])
    Y = df['Class']

    print("Shape of X : ",X.shape)
    print("Shape of Y : ",Y.shape)

    print(border)
    print("Input columns : ",X.columns.to_list())
    print("Output columns : Class")
    print(border)

    # Split the dataset for training and testing
                    
    X_train, X_test, Y_train, Y_test = train_test_split(X,Y,test_size= 0.5, random_state= 42, stratify=Y)

    print("Details of training and tesing data")

    print("Shape of X_train : ",X_train.shape)
    print("Shape of X_test : ",X_test.shape)
    print("Shape of Y_train : ",Y_train.shape)
    print("Shape of X_test : ",Y_test.shape)
    
    ##############################################################
    # Step 3 : Train the model
    ##############################################################

    print(border)
    print("Step 3 : Train the model")
    print(border)

    # Model Creation 
    model = KNeighborsClassifier(n_neighbors=7)

    # Train the model
    model = model.fit(X_train,Y_train)
    print("Model training completed")

    ##############################################################
    # Step 4 : Test the model
    ##############################################################

    print(border)
    print("Step 4 : Test the model")
    print(border)

    Y_pred = model.predict(X_test)

    ##############################################################
    # Step 5 : Calculate Accuracy
    ##############################################################

    print(border)
    print("Step 5 : Calculate Accuracy")
    print(border)

    accuracy = accuracy_score(Y_test,Y_pred)
    print("Accuracy of the model is : ",accuracy*100,"%")

    print(border)

def main():
    Classifier("WinePredictor.csv")

if __name__ == "__main__":
    main()