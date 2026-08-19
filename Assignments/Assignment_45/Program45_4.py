# Plot a pie chart of subject marks for 'Sagar'.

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

    df['Gender'] = ['Male', 'Male', 'Female']

    sagar = df[df['Name'] == 'Sagar']

    subjects = ["Math", "Science", "English"]
        
    marks = [
        sagar["Math"].iloc[0],
        sagar["Science"].iloc[0],
        sagar["English"].iloc[0]
    ]

    plt.pie(marks,
            labels= subjects,
            autopct="%1.1f%%")

    plt.title("Sagar's Subject Marks")
    plt.show()

if __name__ == "__main__":
    main()