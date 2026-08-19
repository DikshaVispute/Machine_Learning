# Normalize the 'Math' scores using Min-Max scaling.

import pandas as pd
from sklearn.preprocessing import MinMaxScaler

def main():

    df = pd.DataFrame({
        'Name' : ['Amit', 'Sagar', 'Pooja'],
        'Math' : [85, 90, 78],
        'Science' : [92, 88, 80],
        'English' : [75, 85, 82]
    })

    print(df)

    scalar = MinMaxScaler()

    df[['Math']] = scalar.fit_transform(df[['Math']])

    print("min-max scaling done on column 'Math'")
    print(df)

if __name__ == "__main__":
    main()