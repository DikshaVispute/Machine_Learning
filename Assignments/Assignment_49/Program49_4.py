# Write a Python program to calculate the Euclidean distance between two points before and after applying
# feature scaling, and explain the difference in results.

import numpy as np
from sklearn.preprocessing import StandardScaler

# (x2 - x1)**2 + (y2 - y1)**2
def Euclidean(P1, P2):
    dist = np.sqrt((P2[0] - P1[0])**2 + (P2[1] - P1[1])**2)
    return dist

def main():
    X = np.array([
        [25,20000],
        [30,40000],
        [35,80000]
    ])

    Y = np.array([40,90000])

    print("Distances before feature scaling : ")
    for x in X:
        dist = Euclidean(x,Y)
        print(f"Distance in {x} : {dist}")

    scaler = StandardScaler()
    X_Scaled = scaler.fit_transform(X)
    Y_Scaled = scaler.transform([Y])

    print("Feature scaling done")
    print(X_Scaled)

    print("Distances after feature scaling : ")
    for x in X_Scaled:
        dist = Euclidean(x,Y_Scaled[0])
        print(f"Distance in {x} : {dist}")

if __name__ == "__main__":
    main()