# Write a Python program using StandardScaler to perform feature scaling on the following dataset:
# [[25,20000],
# [30,40000],
# [35,80000]]
# Print the scaled dataset.

import numpy as np
from sklearn.preprocessing import StandardScaler

def main():
    X = np.array([
        [25,20000],
        [30,40000],
        [35,80000]
    ])

    scaler = StandardScaler()
    X_Scaled = scaler.fit_transform(X)

    print("Feature scaling done")
    print(X_Scaled)

if __name__ == "__main__":
    main()