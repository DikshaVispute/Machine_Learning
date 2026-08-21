# Using the same dataset from above question, calculate model performance.
# Tasks
# 1. Predict all Y values using regression equation.
# 2. Calculate:
# • Mean Squared Error (MSE)
# • R2 Score
# Show all intermediate calculations.

from sklearn.metrics import mean_squared_error,r2_score

def LinearReg():
    border = "-"*50
    print(border)
    print("Linear Regression")
    print(border)

    X = [1,2,3,4,5]
    Y = [3,4,2,4,5]

    print("Independent Variables : ")
    print(X)

    print("Dependent Variables : ")
    print(Y)

    print(border)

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

    print(border)

    # Calculating slope
    # m = (X - X_mean)(Y - Y_mean) / (X - X_mean)**2

    numerator = 0
    denomerator = 0 

    for i in range(len(X)):
        numerator = numerator + ((X[i] - X_mean) * (Y[i] - Y_mean))
        denomerator = denomerator + ((X[i] - X_mean) ** 2)

    slope = numerator / denomerator
    print("Slope of line : ",slope)

    print(border)

    # calculating Y intercept 
    # y = mx + c
    # Y_mean = m * X_mean + c
    # c = Y_mean - m * X_mean

    c = Y_mean - slope * X_mean
    print("Y intercept : ", c)

    print(border)

    # Predicting Y for all X values
    Y_pred = []

    for x in X:
        y = slope * x + c
        Y_pred.append(y)

    print(Y_pred)

    # Calculating mean_squared_error,r2_score
    MSE = mean_squared_error(Y, Y_pred)
    R2 = r2_score(Y, Y_pred)

    print("MSE : ",MSE)
    print("R2 : ",R2)

    print(border)

def main():
    LinearReg()

if __name__ == "__main__":
    main()