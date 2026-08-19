# Replace 'Pooja' with 'Puja' in the 'Name' column.

import pandas as pd

def main():

    df = pd.DataFrame({
        'Name' : ['Amit', 'Sagar', 'Pooja'],
        'Math' : [85, 90, 78],
        'Science' : [92, 88, 80],
        'English' : [75, 85, 82]
    })

    print(df)

    old_name = input("Enter the existing name you want to change from dataset :")
    new_name = input(f"Enter new name to replace with {old_name} : ")

    df['Name'] = df['Name'].replace(old_name,new_name)

    print(df)

if __name__ == "__main__":
    main()