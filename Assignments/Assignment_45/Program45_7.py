# Export the final DataFrame to a CSV file.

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
    print(df)

    df['Status'] = np.where(df['Total'] >= 250, 'Pass','Fail')

    print(df)

    df.to_csv("Student.csv", index= False)

    print("Data successfully exported to csv file.")
    
if __name__ == "__main__":
    main()