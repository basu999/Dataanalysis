"""import numpy as np

arr=np.array([10,20,30,40,50])"""
"""print(arr)"""

"""print(arr[0])
print(arr[4])"""

"""print(arr[-1])
print(arr[-2])"""

"""print(arr[1:4])"""

"""print(arr[:3])"""

"""print(arr[2:])"""

"""print(arr[::2])"""

"""print(arr[::-1])"""

"""arr[2]=99
print(arr)"""

"""arr[1:3]=[77,88]
print(arr)"""

"""print(arr[arr>30])"""

"""print(arr[[0,2,4]])"""

"""indices=np.where(arr>20)
print(indices)
print(arr[indices])"""

"""idx=[1,3]
print(arr[idx])"""


import numpy as np
arr2d=np.array([[1,2,3],
                [4,5,6],
                [7,8,9]])
"""print(arr2d)"""

"""print(arr2d[0,1])"""

"""print(arr2d[2][1])"""

"""print(arr2d[1])"""

"""print(arr2d[:,2])"""

"""mas=arr2d%2==0
print(arr2d[mas])"""

"""print(np.where(arr2d>5))"""

print(np.diagonal(arr2d))
