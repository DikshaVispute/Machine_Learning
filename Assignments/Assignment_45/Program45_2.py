# Create a gender column and perform one-hot encoding.

import pandas as pd

def main():

    df = pd.DataFrame({
        'Name' : ['Amit', 'Sagar', 'Pooja'],
        'Math' : [85, 90, 78],
        'Science' : [92, 88, 80],
        'English' : [75, 85, 82]
    })

    print(df)

    df['Gender'] = ['Male', 'Male', 'Female']
    print(df)

    df = pd.get_dummies(
        df,
        columns=['Gender'],
        dtype= int
    )

    print(df)

if __name__ == "__main__":
    main()