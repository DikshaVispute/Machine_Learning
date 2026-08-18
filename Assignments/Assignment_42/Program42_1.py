# Write a Python program that classifies a new data point using the K-Nearest Neighbors algorithm.
# The algorithm should be implemented manually without using any machine learning library.
# The program should:
# • Calculate Euclidean distance
# • Sort distances
# • Select K nearest neighbors
# • Predict the class based on majority voting
# Dataset

# Tasks
# 1. Accept X and Y coordinates of a new point from the user.
# 2. Compute Euclidean distance from all dataset points.
# 3. Sort the distances.
# 4. Select K = 3 nearest neighbors.
# 5. Predict the class label.
# Input Format
# Enter X coordinate: 2
# Enter Y coordinate: 2
# Expected Output
# Nearest Neighbors:
# A - Distance: 1.0
# B - Distance: 1.0
# C - Distance: 1.41
# Predicted Class: Red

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
        {'Point' : 'D', 'X' : 6, 'Y' : 5, 'Label' : 'Blue'}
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

    nearest = sorted_data[:k]

    print("Nearest neighours are : ")
    for d in nearest:
        print(f"{d['Point']} - Distance : {d['Distance']}")

    print(border)

    votes = {}
    
    for n in nearest:
        Label = n['Label']
        votes[Label] = votes.get(Label, 0) + 1

    iMax = 0
    Name = ""

    for d in votes:
        if(votes[d] > iMax):
            iMax = votes[d]
            Name = d

    print(border)
    print("Predicted Class : ",Name)
    print(border)

def main():
    KNNClassifier(3)

if __name__ == "__main__":
    main()