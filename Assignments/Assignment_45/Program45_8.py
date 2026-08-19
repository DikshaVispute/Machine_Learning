# Plot a histogram of math marks.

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
    print(df)

    df['Status'] = np.where(df['Total'] >= 250, 'Pass','Fail')

    print(df)

    plt.hist(
        df['Math'],
        bins= 5
    )

    plt.title("Histogram of math marks")
    plt.xlabel("Math Marks")
    plt.ylabel("Number of Students")

    plt.show()
    
if __name__ == "__main__":
    main()