import csv
import pandas as pd

try:
    with open('basic-data.csv',mode='r',encoding='utf-8') as f:

        reader=csv.reader(f) # reads the file row by row
        for row in reader:
            print(row)


        dictread=csv.DictReader(f) #reads the file as dictionaries
        for row in dictread:
            print(row.get('ID','Missing'))
except OSError as oe:
    print('Error:',oe)

data=[[101,'Name_101',56,'Country_1,email_101@example.com'],
      [102,'Name_102',55,'Country_2','email_102@example.com']
]

try:
    with open('basic-data.csv','a',newline='') as f:
        writer=csv.writer(f)
        writer.writerows(data) # writes the rows at once
except OSError as oe:
    print(oe)


df=pd.read_csv('basic-data.csv') # loads csv into a dataframe
print(df)
data=df.to_json('converted.json',orient='records',indent=4)
