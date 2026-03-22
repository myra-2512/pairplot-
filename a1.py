import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt


house_df=pd.read_csv('USA_Housing (1).csv')

print(house_df.head())

print(house_df.info())

print(house_df.columns)

house_df.drop(columns=['Address'], inplace=True)

print(sns.pairplot(house_df))

print(sns.heatmap(house_df.corr(),annot=True))

plt.show()