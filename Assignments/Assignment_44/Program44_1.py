# Create a DataFrame for student marks and print basic information like shape, columns, and
# data types.
# data = {
# 'Name': ['Amit', 'Sagar', 'Pooja'],
# 'Math': [85, 90, 78],
# 'Science': [92, 88, 80],
# 'English': [75, 85, 82]
# }

import pandas as pd

def main():

    df = pd.DataFrame({
        'Name' : ['Amit', 'Sagar', 'Pooja'],
        'Math' : [85, 90, 78],
        'Science' : [92, 88, 80],
        'English' : [75, 85, 82]
    })

    print(df)
    print(type(df))

    print("Shape of the dataset : ",df.shape)
    print("Columns of the dataset : ",list(df.columns))
    print("Datatype : ")
    print(df.dtypes)

if __name__ == "__main__":
    main()