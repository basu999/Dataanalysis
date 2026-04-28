import pandas as pd

"""data=[10,20,30,40,50]
my_series=pd.Series(data)
print(my_series)

print(my_series[2])"""

"""a=[1,3,5]
my_series=pd.Series(a,index=["x","y","z"])
print(my_series["y"])"""

"""grades={"sem1":3.25,"sem2":3.28,"sem3":3.75}
my_series=pd.Series(grades)
print(my_series)"""

"""grades={"sem1":3.25,"sem2":3.28,"sem3":3.75}
my_series=pd.Series(grades,index=["sem1","sem2"])
print(my_series)"""

"""data={'name':['jhon','alice','bob'],
      'age':[25,30,35],
      'city':['new yark','london','paris']}"""
"""df=pd.DataFrame(data)
print(df)"""

"""df=pd.DataFrame(data,columns=['name','age','city'])
print(df)"""

"""df=pd.DataFrame(data)
df.set_index('name',inplace=True)
print(df)"""

"""df=pd.DataFrame(data)
df=pd.DataFrame(data,index=pd.RangeIndex(5,8,name='index'))
print(df)"""

"""df=pd.DataFrame(data)
print("Original DataFrame:")
print(df)

df.rename(index={0:'a',1:'b',2:'c'},inplace=True)
print('modified DataFrame:')
print(df)"""

"""df=pd.DataFrame(data)
second_row=df.iloc[1]
print(second_row)"""

"""df=pd.DataFrame(data)
print(df.index)
print(df.index.values)"""

"""data=[2,4,6,8]
arr1=pd.array(data)
print(arr1)"""


"""int_array = pd.array([1, 2, 3, 4, 5], dtype='int')
print(int_array)
print()

float_array = pd.array([1.1, 2.2, 3.3, 4.4, 5.5], dtype='float')
print(float_array)
print()

string_array = pd.array(['apple', 'banana', 'cherry', 'date'], dtype='str')
print(string_array)
print(

bool_array = pd.array([True, False, True, False], dtype='bool')
print(bool_array)
print())"""

"""arr = pd.array([18, 20, 19, 21, 22])

arr_series = pd.Series(arr)

print(arr_series)"""

"""data = {'Name': ['John', 'Alice', 'Bob', 'Emma', 'Mike', 'Sarah', 'David', 'Linda', 'Tom', 'Emily'],
        'Age': [25, 30, 35, 28, 32, 27, 40, 33, 29, 31],
        'City': ['New York', 'Paris', 'London', 'Sydney', 'Tokyo', 'Berlin', 'Rome', 'Madrid', 'Toronto', 'Moscow']}
df = pd.DataFrame(data)

# display the first three rows
print('First Three Rows:')
print(df.head(3))
print()

# display the first five rows
print('First Five Rows:')
print(df.head())"""

"""data = {'Name': ['John', 'Alice', 'Bob', 'Emma', 'Mike', 'Sarah', 'David', 'Linda', 'Tom', 'Emily'],
        'Age': [25, 30, 35, 28, 32, 27, 40, 33, 29, 31],
        'City': ['New York', 'Paris', 'London', 'Sydney', 'Tokyo', 'Berlin', 'Rome', 'Madrid', 'Toronto', 'Moscow']}

df = pd.DataFrame(data)

# display the last three rows
print('Last Three Rows:')
print(df.tail(3))
print()

# display the last five rows
print('Last Five Rows:')
print(df.tail())"""

"""data = {'Name': ['John', 'Alice', 'Bob', 'Emma', 'Mike', 'Sarah', 'David', 'Linda', 'Tom', 'Emily'],
        'Age': [25, 30, 35, 28, 32, 27, 40, 33, 29, 31],
        'City': ['New York', 'Paris', 'London', 'Sydney', 'Tokyo', 'Berlin', 'Rome', 'Madrid', 'Toronto', 'Moscow']}
df = pd.DataFrame(data)

# get info about dataframe
df.info()"""

data = {'Name': ['John', 'Emma', 'Michael', 'Sophia'],
        'Height': [5.5, 6.0, 5.8, 5.3],
        'Qualification': ['BSc', 'BBA', 'MBA', 'BSc']}

# convert the dictionary into a DataFrame
df = pd.DataFrame(data)

# declare a new list
address = ['New York', 'London', 'Sydney', 'Toronto']

# assign the list as a column
df['Address'] = address

print(df)