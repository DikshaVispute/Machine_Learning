# Write a Python program that calculates the mean of a dataset using NumPy for the following values:
# [6, 7, 8, 9, 10, 11, 12]

import numpy as np

def main():
    X = np.array([6, 7, 8, 9, 10, 11, 12])

    print("Mean of data : ",np.mean(X))

if __name__ == "__main__":
    main()