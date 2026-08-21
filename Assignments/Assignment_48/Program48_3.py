# Consider below task
# 1. Train linear regression model.
# 2. Predict salary for 6 years of experience.
# 3. Plot regression line using matplotlib.
# Dataset
# Experience Salary
#    1       20000
#    2       25000
#    3       30000
#    4       35000
#    5       40000

# Expected Output
# Predicted Salary for 6 Years Experience: ₹45000
# Graph should display:
# • Data points
# • Regression line

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error,r2_score
import matplotlib.pyplot as plt
import numpy as np

def LinearReg():
    border = "-"*50

    print(border)

    X = np.array([[1],[2],[3],[4],[5]])
    Y = np.array([20000, 25000, 30000, 35000, 40000])

    print("Independent variables are : ",X)
    print("Dependent variables are : ",Y)

    print(border)

    model = LinearRegression()

    model = model.fit(X, Y)

    Y_Pred = model.predict([[6]])

    print("Predicted salary for 6 years is : ",int(Y_Pred[0]))
    print(border)

    # Predict Y values for regression line
    Y_Pred2 = model.predict(X)

    # Plot actual data points
    plt.scatter(X, Y, marker= "o", label = "Actual Data")

    # Plot regression line
    plt.plot(X, Y_Pred2,label="Regression Line")

    plt.title("Experience vs Salary")
    plt.xlabel("Years of Experience")
    plt.ylabel("Salary")

    plt.legend()
    plt.show()

def main():
    LinearReg()

if __name__ == "__main__":
    main()