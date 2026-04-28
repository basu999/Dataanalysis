#PROGRAM1
"""import pandas as pd

data = {'Name': ['John', 'Alice', 'Bob', 'Emma', 'Mike', 'Sarah', 'David', 'Linda', 'Tom', 'Emily'],
        'Age': [25, 30, 35, 28, 32, 27, 40, 33, 29, 31],
        'City': ['New York', 'Paris', 'London', 'Sydney', 'Tokyo', 'Berlin', 'Rome', 'Madrid', 'Toronto', 'Moscow']}
df = pd.DataFrame(data)

print('First Three Rows:')
print(df.head(3))
print()

print('First Five Rows:')
print(df.head())"""

#PROGRAM2
"""import pandas as pd

data = {'Name': ['John', 'Alice', 'Bob', 'Emma', 'Mike', 'Sarah', 'David', 'Linda', 'Tom', 'Emily'],
        'Age': [25, 30, 35, 28, 32, 27, 40, 33, 29, 31],
        'City': ['New York', 'Paris', 'London', 'Sydney', 'Tokyo', 'Berlin', 'Rome', 'Madrid', 'Toronto', 'Moscow']}

df = pd.DataFrame(data)

print('Last Three Rows:')
print(df.tail(3))
print()

print('Last Five Rows:')
print(df.tail())"""


#PROGRAM3
"""import pandas as pd

data = {'Name': ['John', 'Alice', 'Bob', 'Emma', 'Mike', 'Sarah', 'David', 'Linda', 'Tom', 'Emily'],
        'Age': [25, 30, 35, 28, 32, 27, 40, 33, 29, 31],
        'City': ['New York', 'Paris', 'London', 'Sydney', 'Tokyo', 'Berlin', 'Rome', 'Madrid', 'Toronto', 'Moscow']}
df = pd.DataFrame(data)

df.info()"""

#PROGRAM4
"""import pandas as pd

data = {'Name': ['John', 'Emma', 'Michael', 'Sophia'],
        'Height': [5.5, 6.0, 5.8, 5.3],
        'Qualification': ['BSc', 'BBA', 'MBA', 'BSc']}

df = pd.DataFrame(data)

address = ['New York', 'London', 'Sydney', 'Toronto']

df['Address'] = address

print(df)"""

#PROGRAM5
"""import pandas as pd

data = {'Name': ['John', 'Emma', 'Michael', 'Sophia'],
        'Height': [5.5, 6.0, 5.8, 5.3],
        'Qualification': ['BSc', 'BBA', 'MBA', 'BSc']}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)
print()

df.loc[len(df.index)] = ['Amy', 5.2, 'BIT'] 

print("Modified DataFrame:")
print(df)"""

#PROGRAM6
"""import pandas as pd

data = {'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Felipe', 'Rita'],
        'Age': [25, 30, 35, 40, 22, 29],
        'City': ['New York', 'London', 'Paris', 'Tokyo', 'Bogota', 'Banglore']}
df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)
print()

df.drop(4, axis=0, inplace=True)

df.drop(index=5, inplace=True)

df.drop([1, 3], axis=0, inplace=True)

print("Modified DataFrame:")
print(df)"""

#PROGRAM7
"""import pandas as pd

data = {'Name': ['Alice', 'Bob', 'Charlie', 'David'],
        'Age': [25, 30, 35, 40],
        'City': ['New York', 'London', 'Paris', 'Tokyo'],
        'Height': ['165', '178', '185', '171'],
        'Profession': ['Engineer', 'Entrepreneur', 'Unemployed', 'Actor'],
        'Marital Status': ['Single', 'Married', 'Divorced', 'Engaged']}
df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)
print()

df.drop('Age', axis=1, inplace=True)

df.drop(columns='Marital Status', inplace=True)

df.drop(['Height', 'Profession'], axis=1, inplace=True)

print("Modified DataFrame:")
print(df)"""

#PROGRAM8
"""import pandas as pd

data = {'Name': ['Alice', 'Bob', 'Charlie', 'David'],
        'Age': [25, 30, 35, 40],
        'City': ['New York', 'London', 'Paris', 'Tokyo']}
df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)
print()

df.rename(columns= {'Name': 'First_Name'}, inplace=True)

df.rename(mapper= {'Age': 'Number', 'City':'Address'}, axis=1, inplace=True)

print("Modified DataFrame:")
print(df)"""

#PROGRAM9
"""import pandas as pd

data = {'Name': ['Alice', 'Bob', 'Charlie', 'David'],
        'Age': [25, 30, 35, 40],
        'City': ['New York', 'London', 'Paris', 'Tokyo']}
df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)
print()

df.rename(index={0: 7}, inplace=True)

df.rename(mapper={1: 10, 2: 100}, axis=0, inplace=True)

print("Modified DataFrame:")
print(df)"""

#PROGRAM10
"""import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': [25, 32, 18, 47, 33],
    'City': ['New York', 'Paris', 'London', 'Tokyo', 'Sydney']
}
df = pd.DataFrame(data)

names = df['Name']

print(names)"""

#PROGRAM11
"""import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': [25, 32, 18, 47, 33],
    'City': ['New York', 'Paris', 'London', 'Tokyo', 'Sydney']
}
df = pd.DataFrame(data)

name_city = df[['Name','City']]

print(name_city)"""

#PROGRAM12
"""import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': [25, 32, 18, 47, 33],
    'City': ['New York', 'Paris', 'London', 'Tokyo', 'Sydney']
}
df = pd.DataFrame(data)

single_row = df.loc[2]

print("Single row:")
print(single_row)
print()

row_list = df.loc[[0, 3, 4]]

print("List of Rows:")
print(row_list)
print()

column_list = df.loc[:,['Name', 'Age']]

print("List of Columns:")
print(column_list)
print()

specific_value = df.loc[1, 'Name']

print("Specific Value:")
print(specific_value)"""

#PROGRAM13
"""import pandas as pd
import numpy as np

# create a dataframe with missing values
data = {
    'A': [1, 2, np.nan, 4, 5],
    'B': [np.nan, 2, 3, 4, 5],
    'C': [1, 2, 3, np.nan, 5],
    'D': [1, 2, 3, 4, 5]
}
df = pd.DataFrame(data)

# replace missing values with mean
df['A'].fillna(value=df['A'].mean(), inplace=True)

# replace missing values with median
df['B'].fillna(value=df['B'].median(), inplace=True)

# replace missing values with mode
df['C'].fillna(value=df['C'].mode()[0], inplace=True)

print(df)"""

