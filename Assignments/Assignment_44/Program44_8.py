# Plot a line chart of marks for 'Amit' across all subjects.a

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
    
    amit = df[df["Name"] == "Amit"]

    subjects = ["Math", "Science", "English"]
    
    marks = [
        amit["Math"].iloc[0],
        amit["Science"].iloc[0],
        amit["English"].iloc[0]
    ]

    plt.plot(subjects,
            marks, 
            marker="o")

    plt.title("Amit's Marks")
    plt.xlabel("Subjects")
    plt.ylabel("Marks")

    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    main()