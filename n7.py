"""import matplotlib.pyplot as plt
import numpy as np"""

"""x=np.array([0,6])
y=np.array([0,250])
plt.plot(x,y)
plt.show()"""

"""x_values =[0, 1, 2, 3, 4, 5]
y_values = [0,1,4,9,16,25]

plt.plot(x_values, y_values)
plt.show()"""

"""x1 =np.array([0, 1, 2, 3, 4, 5])
y1 =np.array( [0,1,4,9,16,25])
x2 =np.array([0, 1, 2, 3, 4, 6])
y2 =np.array([0,2,4,6,10,22])

plt.plot(x1, y1)
plt.plot(x2, y2)
plt.show()"""

"""x=np.array([0, 1, 2, 3])
y=np.array([3,8,1,10])

plt.subplot(1, 2, 1)
plt.plot(x,y)

x=np.array([0, 1, 2, 3])
y=np.array([10,20,30,40])

plt.subplot(1, 2, 2)
plt.plot(x,y)

plt.show()"""

"""import pandas as pd
import matplotlib.pyplot as plt
car = ['Audi', 'Benz', 'Alto', 'Glanza', 'Swift', 'Tesla']
weight = [0.48, 1.7, 2.2, 2.4, 5.6, 3.9]

data = {'Car': car, 'Weight': weight}
df = pd.DataFrame(data)

print(df)

df.plot(x='Car',y='Weight', kind='bar',color='red')
plt.xlabel('Car')
plt.ylabel('Weight')
plt.title('Car Distributions')
plt.grid()
plt.show()"""

"""import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

fig=plt.figure()
ax=fig.add_subplot(111,projection='3d')

x=np.random.rand(50)
y=np.random.rand(50)
z=np.random.rand(50)

ax.scatter(x,y,z)

def rotate(angle):
    ax.view_init(65,angle)
    
ani=FuncAnimation(fig,rotate,frames=np.arange(0,360,2),interval=100)
plt.show()"""

"""import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np

# Sample data
x = np.random.randint(1, 20, 50)
y = np.random.randint(1, 20, 50)
z = np.random.randint(1, 20, 50)

# Create figure
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Scatter plot
ax.scatter(x, y, z, c='blue', marker='o')

# Labels
ax.set_xlabel('X Axis')
ax.set_ylabel('Y Axis')
ax.set_zlabel('Z Axis')

plt.title("3D Scatter Plot")
plt.show()"""

