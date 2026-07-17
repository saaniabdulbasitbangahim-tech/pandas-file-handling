import pandas as pd
import numpy as np


#        FOR CSV FILE (.csv)
df_csv = pd.read_csv("C:/Users/ABDUL-BASIT BANGAHIM/Desktop/Teen_Mental_Health_Dataset.csv")   # Reading the CSV file.
head_of_csv = df_csv.head(6)       
tail_of_csv = df_csv.tail(6)
 
print(f'The Original DataFrame is:\n{df_csv}\n')         # This prints the entire datasets.
print(f'The First 6 rows are:\n{head_of_csv}\n')         # This prints the first 6 rows of the csv datasets.
print(f'The last 6 rows are: \n{tail_of_csv}\n')         # This prints the last 6 rows of the csv datasets.
print(df_csv[['age','gender','sleep_hours']])            # This prints 3 columns from the csv datasets.
print(f"Minimum: \n{df_csv['age'].min()}\n")             # This prints the minimum value of the age.
print(f"The maximum value is: \n{df_csv['age'].max()}")  # This prints the maximum value for age.
df_csv.info()                                            # This prints the information of the csv file.  
print(f'The summary of the data is: \n{df_csv.describe()}') # This prints the summary of the dataset, which includes the mean, median, max_value e.t.c


#       FOR PARQUET FILE (.parquet)
df_parquet = pd.read_parquet('c:/Users/ABDUL-BASIT BANGAHIM/Downloads/sample1.parquet')        # Reading the parquet file.
head_of_parquet = df_parquet.head(6)
tail_of_parquet = df_parquet.tail(6)

print(f'The Original parquet dataframe is: \n{df_parquet}\n')               # This prints the entire parquet file.
print(f'The Head of the Parquet Dataframe is:\n{head_of_parquet}\n')        # This prints the first 6 rows of the parquet datasets.
print(f'The Tail of the parquet Datafrane is:\n{tail_of_parquet}\n')        # This prints the last 6 rows of the parquet datasets.
print(f"The 3 columns are:\n{df_parquet[['Name','Department','Skills']]}")  # This prints 3 columns from the parquet datasets.
df_parquet.info()                                                           # This prints the information about the parquet file.


#       FOR EXCEL FILE (.xlsx)
df_excel = pd.read_excel(f'c:/Users/ABDUL-BASIT BANGAHIM/Downloads/Titanic.xlsx')
head_of_excel = df_excel.head(6)
tail_of_excel = df_excel.tail(6)

print(f'The original excel dataframe:\n{df_excel}\n')                 # This prints the entire excel datasets.
print(f'The first 6 rows of are:\n{head_of_excel}\n')                 # This prints the first 6 rows of the excel datasets.
print(f'the last 6 rows of are:\n{tail_of_excel}\n')                  # This prints the last 6 rows of the excel datasets.
print(f"The 3 columns are: \n{df_excel[['Name','Age','Sex']]}")       # This prints 3 columns from the excel datasets.
print(f"The mean of the age is:\n{df_excel['Age'].mean()} years.")    # This prints the mean of the salary.

#       FOR THE JSON FILE (.json)
df_json = pd.read_json('c:/Users/ABDUL-BASIT BANGAHIM/Downloads/Sarcasm_Headlines_Dataset.json', lines=True)    # Lines=Trues because the json file contains multiple json files
head_of_json = df_json.head(6)
tail_of_json = df_json.tail(6)

print(f'The Original Json DataFrame is:\n{df_json}\n')    # This prints the entire JSON datasets.
print(f'The first 6 rows is:\n{head_of_json}\n')          # This prints the first 5 rows of the json 
print(f'The Last 6 rows is:\n{tail_of_json}\n')           # This prints the last 6 rows of the json file
print(f"The 3 columns are:\n{df_json[['article_link','headline','is_sarcastic']]}\n")  # This prints 3 columns from the json datasets


#        FOR THE PICKLE FILE
     # Reading the CSV file, couldn't find a pickle so I converted the csv file int a pickle file
df_csv.to_pickle("C:/Users/ABDUL-BASIT BANGAHIM/Downloads/Teen_Mental_Health_Dataset.pkl")         # This converts the csv file into a pickle file.
df_pkl = pd.read_pickle("C:/Users/ABDUL-BASIT BANGAHIM/Downloads/Teen_Mental_Health_Dataset.pkl")  # This reads the pickle file 
head_of_pkl = df_pkl.head(6)
tail_of_pkl = df_pkl.tail(6)

print(f'The Original pickle dataframe:\n{df_pkl}\n')                    # This prints the pickle file.
print(f'The first 6 rows are:\n{head_of_pkl}\n')                        # This prints the first 6 rows of the pickle datasets.
print(f'The last 6 rows are:\n{tail_of_pkl}\n')                         # This prints the last 6 rows of the pickle datasets.
print(f"The 3 columns are:\n{df_pkl[['age','gender','sleep_hours']]}")  # This prints 3 columns of the pickle datasets.
