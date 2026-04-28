import numpy as np

"""arr = np.arange(10)
print(arr)"""

"""arr = np.arange(1, 10).reshape(3, 3)
print(arr)"""

"""zeros = [0] * 10
ones = [1] * 10
print(zeros)
print(ones)"""

"""arr = []
step = 1 / 4  

for i in range(5):
    arr.append(i * step)

print(arr)"""

"""a=np.array([2,4,6,8])
a=a*3
print(a)"""

"""a=np.array([1,2,3])
b=np.array([4,5,6])
result=a+b
print(result)"""

"""import random
import statistics
import math

# create random array of size 50
arr = [random.randint(1, 100) for _ in range(50)]

mean = sum(arr) / len(arr)
median = statistics.median(arr)

# standard deviation (manual)
variance = sum((x - mean) ** 2 for x in arr) / len(arr)
std_dev = math.sqrt(variance)

print("Array:", arr)
print("Mean:", mean)
print("Median:", median)
print("Standard Deviation:", std_dev)"""

"""arr = list(range(1, 21))
# first 5 elements
first_five = arr[:5]

# last 5 elements
last_five = arr[-5:]

# every second element
every_second = arr[::2]

print("First 5:", first_five)
print("Last 5:", last_five)
print("Every second element:", every_second)"""


"""arr = np.array([10, 20, 30, 40, 50])

normalized = (arr - arr.min()) / (arr.max() - arr.min())

print(normalized)"""




