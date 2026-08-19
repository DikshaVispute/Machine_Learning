# Display students who scored more than 85 in Science.

import pandas as pd

def main():

    df = pd.DataFrame({
        'Name' : ['Amit', 'Sagar', 'Pooja'],
        'Math' : [85, 90, 78],
        'Science' : [92, 88, 80],
        'English' : [75, 85, 82]
    })

    print("Student scored more than 85 in science : ")

    result = df[df['Science'] > 85]
    print(result)

if __name__ == "__main__":
    main()