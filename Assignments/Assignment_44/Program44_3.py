# Add a new column 'Total' to the DataFrame as the sum of all subject marks.

import pandas as pd

def main():

    df = pd.DataFrame({
        'Name' : ['Amit', 'Sagar', 'Pooja'],
        'Math' : [85, 90, 78],
        'Science' : [92, 88, 80],
        'English' : [75, 85, 82]
    })

    df['Total'] = df['Math'] + df['Science'] + df['English']

    print(df)
    print("New column named 'Total' added successfully")

if __name__ == "__main__":
    main()