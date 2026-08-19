# Create a bar plot of student names vs total marks.

import pandas as pd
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
    
    plt.bar(
        df['Name'],
        df['Total']
    )

    plt.title("Bar plot")

    plt.xlabel("Students Name")
    plt.ylabel("Totak Marks")

    plt.show()

if __name__ == "__main__":
    main()