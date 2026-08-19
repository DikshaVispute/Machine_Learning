# Rename 'Math' column to 'Mathematics'.

import pandas as pd
import numpy as np

def main():

    df = pd.DataFrame({
        'Name' : ['Amit', 'Sagar', 'Pooja'],
        'Math' : [85, 90, 78],
        'Science' : [92, 88, 80],
        'English' : [75, 85, 82]
    })

    print(df)

    df['Total'] = df['Math'] + df['Science'] + df['English']

    df['Status'] = np.where(df['Total'] >= 250, 'Pass','Fail')

    print(df)

    df.rename(columns={'Math' : 'Mathematics'}, inplace = True)

    print("Column name changed successfully from 'Math' to 'Mathematics'.")
    print(df)
    
if __name__ == "__main__":
    main()