# Group students by gender and calculate average marks.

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

    result = df.groupby('Gender')[['Math','Science','English']].mean()

    print("\nAverage marks by gender : ")
    print(result)

if __name__ == "__main__":
    main()