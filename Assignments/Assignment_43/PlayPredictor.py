###################################################################
# Marvellous Play Predictor
###################################################################

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn. metrics import accuracy_score

def CheckAccuracy(X, Y, k):

    # Split tha data for training and testing
    X_train, X_test, Y_train , Y_test = train_test_split(X,Y,test_size=0.5, random_state= 42)

    # model creation
    model = KNeighborsClassifier(n_neighbors=k)

    # train tthe model 
    model = model.fit(X_train, Y_train)

    # test the model
    Y_pred = model.predict(X_test)

    # Calculate Accuracy 
    accuracy = accuracy_score(Y_test, Y_pred)

    return accuracy*100

def PlayPredictor(DataPath):
    border = "-"*50

    #############################################################
    # Step 1 : Load the Data
    #############################################################
    
    print(border)
    print("Step 1 : Load the Data")
    print(border)

    df = pd.read_csv(DataPath)

    print("Data loaded successfully...")
    print("First 5 records :")
    print(df.head())

    print(border)

    #############################################################
    # Step 2 : Clean, Prepare and Manipulate the Data
    #############################################################
    
    print(border)
    print("Step 2 : Clean, Prepare and Manipulate the Data")
    print(border)

    # Remove unwanted columns
    df = df.drop(columns= ['Unnamed: 0'])
    print(df.head())
    print("Unwanted column removed successfully")

    print(border)
    
    # Analyze the data
    print("Shape of the dataset : ",df.shape)
    print("Columns from the dataset : ",list(df.columns))

    print(border)

    # Replace categorical values with numerical values
    encode = LabelEncoder()

    print(df.dtypes)
    print(border)

    for column in df.columns:
        if df[column].dtype == "str":
            df[column] = encode.fit_transform(df[column])

    print("Encoding done successfully")
    print(df.head())
    print(border)

    print("Missing values : ")
    print(df.isnull().sum())

    print(border)

    print("Statistical report : ")
    print(df.describe())

    print(border)

    #############################################################
    # Step 3 : Train the Data
    #############################################################
    
    print(border)
    print("Step 3 : Train the Data")
    print(border)

    # Separate dependent and independent variables 
    X = df[['Whether','Temperature']]
    Y = df['Play']

    print("Shape of features : ",X.shape)
    print("Shape of label : ",Y.shape)
    print(border)

    # Model Creation 
    model = KNeighborsClassifier(n_neighbors= 3)

    # Train the model
    model = model.fit(X,Y)

    print("Model trained successfully..")
    print(border)

    #############################################################
    # Step 4 : Test the Data
    #############################################################

    print(border)
    print("Step 4 : Test the Data")
    print(border)

    print("Enter values to predict :")
    print("For wether enter (Sunny - 2),(Overcast - 0),(rainy - 1)")
    print("For temperature enter (Hot - 1), (Mild - 2), (Cool - 0)")

    wether = int(input("Enter wether : "))
    temperature = int(input("Enter temperature : "))

    new_data = pd.DataFrame([{
        "Whether": wether,
        "Temperature": temperature
    }])

    Y_Pred = model.predict(new_data)

    if(Y_Pred[0] == 1):
        print("Predicted asnwer is : Yes")
    else:
        print("Predicted asnwer is : No")

    print(border)

    #############################################################
    # Step 5 : Calculate Accuracy
    #############################################################

    print(border)
    print("Step 5 : Calculate Accuracy")
    print(border)

    for k in[1,3,5,6]:
        accuracy = CheckAccuracy(X, Y, k)
        print(f"Accuracy with k = {k} : {accuracy} %")

    print(border)

def main():
    PlayPredictor("PlayPredictor.csv")

if __name__ == "__main__":
    main()