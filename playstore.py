#loading data to the pandas

#DAY 1

import numpy as np
import pandas as pd
df=pd.read_csv("papps.csv")
print(df)

#data exploration

#knowing basic details
# print(df.info())

#to check rows and columns
# print("shape:",df.shape)

#to check breif data or top 5 data
# print(df.head())

#describe gives basic stati data
# print(df.describe())

#to check different categories

# print("unique Categ:",df['Category'].nunique())
# print("sample Categ:",df['Category'].unique()[:5])

#to check number of duplicates
# print("Duplicate rows:",df.duplicated().sum())

#to check missing values
# print(df.isnull().sum())

#we need to fill missing data if any data is missing
#for filling missing value we need to take the mean value of the column

# print(df['Rating'].fillna(df['Rating'].mean(),inplace=True))

#removing duplicates

# print(df.drop_duplicates(inplace=True))
# print("Duplicate Rows removed , new shape is :",df.shape)

#changing or choosing suitable things
# df['Price']=df['Price'].astype(str).str.strip()
# df['Installs']=df['Installs'].astype(str).str.strip()
# df['Reviews']=df['Reviews'].astype(str).str.strip()

# df['Price']=df['Price'].str.replace('$',"",regex=False)
# df['Price']=pd.to_numeric(df['Price'],errors='coerce')

# df['Installs']=df['Installs'].str.replace('+',"",regex=False)
# df['Installs']=df['Installs'].str.replace(',',"",regex=False)
# df['Installs']=pd.to_numeric(df['Installs'],errors='coerce')

# df['Reviews']=pd.to_numeric(df['Reviews'],errors='coerce')
# df.dropna(subset=['Price','Installs','Reviews'],inplace=True)

# print("Data Type Cleaning Done")
# df[['App','Price','Installs','Reviews']].head()

# df.describe()

# df=df[df['Rating']<=5]

#find paid and unpaid apps
# df['isPaid']=df['Type'].apply(lambda X: 1 if X=='Paid' else 0)
# print(df[['App','Type','isPaid']].head())

#SAVING CLEANED CSV FILE

# df.to_csv('cleaned_playstore.csv',index=False)
# print("Cleaned Dataset Saved as cleaned_playstore.csv")

# *******************************************************************************************************
#DAY 2
# *******************************************************************************************************

import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("cleaned_playstore.csv")
sns.set(style="whitegrid")
print("shape:",df.shape)

print(df.head())

print(df.info())
print("\n Missing Values:\n",df.isnull().sum())

# print(df.describe())

#creating insights
top_categories=df['Category'].value_counts().head(10)
print("Top 10 categories:\n",top_categories)

plt.figure(figsize=(10,6))
sns.barplot(x=top_categories.values,y=top_categories.index,palette='viridis')
plt.title('Top categories')
plt.xlabel('number of apps')
plt.ylabel('Category')
plt.show()

avg_rating=df.groupby('Category')['Rating'].mean().sort_values(ascending=False).head(10)
print("Average Rating by Category:\n",avg_rating)
plt.figure(figsize=(10,6))
sns.barplot(x=avg_rating.values,y=avg_rating.index,palette='viridis')
plt.title('Average Ratings by category')
plt.xlabel('Average rating')
plt.ylabel('Category')
plt.show()

app_types=df['Type'].value_counts()
print("App Types:\n",app_types)

plt.figure(figsize=(8,6))
sns.barplot(x=app_types.index,y=app_types.values,palette='coolwarm')
plt.title('App types')
plt.xlabel('Number of Apps')
plt.ylabel('Type')
plt.show()

plt.figure(figsize=(10,6))
sns.histplot(df['Rating'],bins=20,kde=True,color='skyblue')
plt.title('App Distribution of Ratings')
plt.xlabel('Rating')
plt.ylabel('Frequency')
plt.show()

plt.figure(figsize=(8,5))
sns.scatterplot(y='Installs',x='Rating',data=df,alpha=0.6,color='green',hue='Type')
plt.xscale('log')
plt.yscale('log')
plt.title('Installs vs Rating(log scale)')
plt.xlabel('Installs')
plt.ylabel('Rating')
plt.legend(title='AppType')
plt.show()

corr=df[['Rating','Reviews','Installs','Price','isPaid']].corr()
print("correlation Matrix:\n",corr)
plt.figure(figsize=(8,6))
sns.heatmap(corr,annot=True,cmap='coolwarm',linewidths=0.5,fmt='.2f')
plt.title('Correlation Heatmap')
plt.show()

df.describe().to_csv('eda_summary.csv')
print("EDA summary saved as eda_summary.csv")

# ****************************************************************************************************************
# DAY 3
# ****************************************************************************************************************


