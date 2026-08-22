############################################################
# Required imports
############################################################

import pandas as pd
from sklearn.model_selection import train_test_split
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

    print("Data loaded Successfully")

def main():
    BreastCancerPredictor()

if __name__ == "__main__":
    main()
