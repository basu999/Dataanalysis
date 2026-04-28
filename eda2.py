"""import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("sales1.csv")

print(df.head())
print(df.info())

plt.hist(df['Sales'])
plt.title("Sales Distribution")
plt.show()

plt.hist(df['Profit'])
plt.title("Profit Distribution")
plt.show()

plt.hist(df['Discount'])
plt.title("Discount Distribution")
plt.show()

print("Skewness of Profit:", df['Profit'].skew())
print("Kurtosis of Profit:", df['Profit'].kurt())

plt.boxplot(df['Discount'])
plt.title("Boxplot of Discount")
plt.show()"""

#pro2

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("retail.csv")

print(df.head())
print(df.info())

df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')

print(df.isnull().sum())

df = df.dropna()

print("Cleaned Data Shape:", df.shape)

"""plt.figure()
sns.histplot(df['Sales'], kde=True)
plt.title("Sales Distribution")
plt.show()

plt.figure()
sns.histplot(df['Profit'], kde=True)
plt.title("Profit Distribution")
plt.show()

df['Category'].value_counts().plot(kind='bar')
plt.title("Orders per Category")
plt.show()

df['Region'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Region Distribution")
plt.show()"""

"""plt.figure()
sns.scatterplot(x='Sales', y='Profit', data=df)
plt.title("Sales vs Profit")
plt.show()

plt.figure()
sns.scatterplot(x='Discount', y='Profit', data=df)
plt.title("Discount vs Profit")
plt.show()

sns.barplot(x='Category', y='Sales', data=df)
plt.title("Category vs Sales")
plt.show()"""

pivot1 = df.pivot_table(values='Profit', index='Region', columns='Category', aggfunc='sum')
sns.heatmap(pivot1, annot=True, fmt=".0f")
plt.title("Region + Category + Profit")
plt.show()

sns.scatterplot(x='Discount', y='Sales', hue='Segment', data=df)
plt.title("Segment + Discount + Sales")
plt.show()

df['Month'] = df['Order Date'].dt.to_period('M')

monthly = df.groupby(['Month', 'Category'])['Sales'].sum().reset_index()

sns.lineplot(x='Month', y='Sales', hue='Category', data=monthly)
plt.xticks(rotation=45)
plt.title("Monthly Sales Trends")
plt.show()