# The value of K plays an important role in the KNN algorithm.
# Write a Python program that demonstrates how prediction changes when K changes.
# Dataset
# Use the same dataset as Assignment 1.
# Tasks
# Predict the class of the same new point using:
# • K = 1
# • K = 3
# • K = 5
# Expected Output
# Prediction Results
# K = 1 → Red
# K = 3 → Red
# K = 5 → Blue
# Explain why the prediction changes when K increases.

import math 

def EUCDistance(P1, P2):
    Distance = math.sqrt((P1['X'] - P2['X'])**2 + (P1['Y'] - P2['Y'])**2)
    return Distance

def KNNClassifier(k = 3):
    border = "-"*50

    print(border)
    print("Marvellous KNN Classifier")
    print(border)

    Data = [
        {'Point' : 'A', 'X' : 1, 'Y' : 2, 'Label' : 'Red'},
        {'Point' : 'B', 'X' : 2, 'Y' : 3, 'Label' : 'Red'},
        {'Point' : 'C', 'X' : 3, 'Y' : 1, 'Label' : 'Blue'},
        {'Point' : 'D', 'X' : 6, 'Y' : 5, 'Label' : 'Blue'},
        {'Point' : 'E', 'X' : 6, 'Y' : 6, 'Label' : 'Blue'},
        {'Point' : 'F', 'X' : 3, 'Y' : 4, 'Label' : 'Red'},
        {'Point' : 'G', 'X' : 3, 'Y' : 2, 'Label' : 'Red'}
    ]

    for i in Data:
        print(i)

    print(border)

    print("Enter X and Y coordinates for new point :")
    x = int(input("X coordinate : "))
    y = int(input("Y coordinate : "))

    print(border)

    new_point = {'X' : x, 'Y' : y}

    for d in Data:
        d['Distance'] = EUCDistance(d,new_point)

    sorted_data = sorted(Data, key= lambda item : item['Distance'])

    for k in [1, 3, 5]:

        nearest = sorted_data[:k]

        votes = {}

        # Count votes
        for n in nearest:

            Label = n['Label']

            votes[Label] = votes.get(Label, 0) + 1

        iMax = 0
        Name = ""

        for d in votes:

            if votes[d] > iMax:
                iMax = votes[d]
                Name = d

        print("K =", k, "→", Name)

        print(border)

def main():
    KNNClassifier()

if __name__ == "__main__":
    main()