import pandas as pd
import numpy as np

df=pd.read_csv('survey.csv')
print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.describe())
print(df.info())
print(df.isnull().sum())
print(df.loc[20:25])
print(df.iloc[25:37])

