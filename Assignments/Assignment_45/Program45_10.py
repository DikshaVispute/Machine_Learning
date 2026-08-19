# Plot a boxplot for English marks to check distribution and outliers.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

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

    plt.boxplot(
        df['English']
    )

    plt.title("Box Plot of English marks")
    plt.ylabel("English Marks")
    plt.xlabel("Subject")

    plt.show()
    
if __name__ == "__main__":
    main()