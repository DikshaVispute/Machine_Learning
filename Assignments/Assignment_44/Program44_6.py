# Sort the DataFrame by 'Total' marks in descending order.

import pandas as pd

def main():

    df = pd.DataFrame({
        'Name' : ['Amit', 'Sagar', 'Pooja'],
        'Math' : [85, 90, 78],
        'Science' : [92, 88, 80],
        'English' : [75, 85, 82]
    })

    print(df)

    df['Total'] = df['Math'] + df['Science'] + df['English']
    
    sorted_data = df.sort_values('Total', ascending=False)

    print("Sorted Data : ")

    print(sorted_data)

if __name__ == "__main__":
    main()