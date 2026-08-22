# Write a Python program that calculates TP, TN, FP, FN for the following arrays:
# actual = [1,1,1,1,0,0,0,0]
# predicted = [1,1,0,1,0,1,0,0]
# Display all four values.

import numpy as np

def main():
    actual = np.array([1,1,1,1,0,0,0,0])
    predicted = np.array([1,1,0,1,0,1,0,0])

    TP = 0
    TN = 0
    FN = 0
    FP = 0

    for i in range(len(actual)):
        if(actual[i] == 1):
            if(actual[i] == predicted[i]):
                TP = TP + 1
            else:
                FN = FN + 1
        else:
            if actual[i] == predicted[i]:
                TN = TN + 1
            else:
                FP = FP + 1

    print("True Positive (TP):", TP)
    print("True Negative (TN):", TN)
    print("False Positive (FP):", FP)
    print("False Negative (FN):", FN)

if __name__ == "__main__":
    main()