import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error,r2_score

border = "-"*50

############################################################
# Step 1 : Load the Data
############################################################

def LoadData(DataPath):

    print(border)
    print("Step 1 : Load the Data")
    print(border)

    df = pd.read_csv(DataPath)

    print("Data Loaded successfully")
    print("First 5 records : ")
    print(df.head())
    print(border)

    return df

############################################################
# Step 2 : Clean, Prepare and Manipulate data
############################################################

def Preprocessing(df):

    print(border)
    print("Step 2 :Clean, Prepare and Manipulate data")
    print(border)

    # remove unwanted columns
    if "Unnamed: 0" in df.columns:
        df = df.drop(columns = ["Unnamed: 0"])

    print(df.head())
    print("Column removed successfully")

    # Shape of dataset
    print(border)
    print("Shape of dataset : ",df.shape)
    print("Columns in dataset : ",list(df.columns))

    # missing values
    print("missing values in the dataset : ")
    print(df.isnull().sum())

    print(border)
    print("Statistical report : ")
    print(df.describe())
    print(border)

    print("Corelation : ")
    print(df.corr())

    print(border)

    # Separate dependent and independent variables

    X = df[['TV','radio','newspaper']]
    Y = df['sales']

    print("Shape of Independent variables",X.shape)
    print("Shape of Dependent variables",Y.shape)

    print(border)

    # split the data for training and testing
    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size= 0.5, random_state= 42)

    return X_train, X_test, Y_train, Y_test

############################################################
# Step 3 : Train the model
############################################################

def TrainModel(X_train, X_test, Y_train, Y_test):

    print(border)
    print("Step 3 : Train the model")
    print(border)

    # model creation
    model = LinearRegression()

    # train the model 
    model = model.fit(X_train, Y_train)
    print("Model trained successfully")
    print(border)

    return model

############################################################
# Step 4 : Test the model
############################################################

def TestModel(model,X_test,Y_test):

    print(border)
    print("Step 4 : Test the model")
    print(border)

    Y_pred = model.predict(X_test)

    print("Expected answers : ")
    print(Y_test[:3])

    print("Predicted answers : ")
    print(Y_pred[:3])

    print(border)

    return Y_pred

############################################################
# Step 5 : Evaluate the model
############################################################

def EvaluateModel(Y_test,Y_pred,model):

    print(border)
    print("Step 5 : Evaluate the model")
    print(border)

    MSE = mean_squared_error(Y_test,Y_pred)
    RMSE = np.sqrt(MSE)

    R2 = r2_score(Y_test,Y_pred)

    print("MSE : ",MSE)
    print("RMSE : ",RMSE)
    print("R2 : ",R2)
    print(border)

    # display Coefficients and intercept
    print("TV Coefficient : ",model.coef_[0])
    print("Radio Coefficient : ",model.coef_[1])
    print("Neaspaper Coefficient : ",model.coef_[2])

    print("Intercept : ",model.intercept_)
    print(border)
    
def PipeLine():

    # Step 1
    df = LoadData("Advertising.csv")

    # Step 2
    X_train, X_test, Y_train, Y_test = Preprocessing(df)

    # Step 3 
    model = TrainModel(X_train, X_test, Y_train, Y_test)

    # Step 4
    Y_pred = TestModel(model,X_test,Y_test)

    # Step 5
    EvaluateModel(Y_test,Y_pred,model)

def main():
    PipeLine()

if __name__ == "__main__":
    main()