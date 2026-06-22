import pandas as pd
import os

#setting up folders paths
raw_folder='data/raw'
processed_folder='data/processed'

#loading csv files  from the raw folder
files =os.listdir(raw_folder)

for file in files:
    if file.endswith('.csv'):
        path=os.path.join(raw_folder,file)
        df=pd.read_csv(path)
        #basic information check
        print(f'file:{file}')
        print(f'shapes:{df.shape}')
        print(f'columns:{df.columns.tolist()}')
        print(df.head())
        print(df.dtypes)
        print('----')