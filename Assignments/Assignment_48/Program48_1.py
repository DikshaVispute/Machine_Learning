# Implement Simple Linear Regression manually without using any ML library.
# Dataset
# X = [1,2,3,4,5]
# Y = [3,4,2,4,5]

# Tasks
# Calculate:
# 1. Mean of X (X̄ )
# 2. Mean of Y (Ȳ)
# 3. Slope (m)
# 4. Intercept (c)
# Expected Output Example
# Mean of X = 3
# Mean of Y = 3.6
# Slope (m) = 0.4
# Intercept (c) = 2.4
# Regression Equation:
# Y = 0.4X + 2.4
# Predicted Y for X = 6 : 4.8

import numpy as np

def LinearReg():
    X = np.array([1,2,3,4,5])
    Y = np.array([3,4,2,4,5])

    print("Independent Variables : ")
    print(X)

    print("Dependent Variables : ")
    print(Y)

    # Calculating mean
    X_sum = 0
    Y_sum = 0

    for i in range(len(X)):
        X_sum = X_sum + X[i]
        Y_sum = Y_sum + Y[i]

    X_mean = X_sum / len(X)
    Y_mean = Y_sum / len(Y)

    print("Mean of X is : ",X_mean)
    print("Mean of Y is : ",Y_mean)

    # Calculating slope
    # m = (X - X_mean)(Y - Y_mean) / (X - X_mean)**2

    numerator = 0
    denomerator = 0 

    for i in range(len(X)):
        numerator = numerator + ((X[i] - X_mean) * (Y[i] - Y_mean))
        denomerator = denomerator + ((X[i] - X_mean) ** 2)

    slope = numerator / denomerator
    print("Slope of line : ",slope)

    # calculating Y intercept 
    # y = mx + c
    # Y_mean = m * X_mean + c
    # c = Y_mean - m * X_mean

    c = Y_mean - slope * X_mean
    print("Y intercept : ", c)

    # Predicting Y for X = 6
    Y_pred = slope * 6 + c
    print("Predicted Y for X = 6 : ", Y_pred)

def main():
    LinearReg()

if __name__ == "__main__":
    main()