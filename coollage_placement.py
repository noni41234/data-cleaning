import pandas as pd
import numpy as np
df=pd.read_csv('College Placements Data.csv')

#print null value
# print(df.isnull().sum())


#string to number transfer
df['gender']=df['gender'].map({'M':1,'F':0})

print(df.head(10))