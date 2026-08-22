# Write a Python program that calculates the variance and standard deviation of the dataset:
# [6, 7, 8, 9, 10, 11, 12]
# Display both results.

import numpy as np

def main():
    X = np.array([6, 7, 8, 9, 10, 11, 12])

    print("Variance of data : ",np.var(X))
    print("Standard Deviation of data : ",np.std(X))

if __name__ == "__main__":
    main()