import matplotlib.pyplot as plt 
import seaborn as sns
import numpy as np
import pandas as pd

# Sample Data
x = [1, 2, 3, 4, 5]
y = [10, 15, 13, 17, 20]
# For bigger dataSets
np.random.seed(42)
data = np.random.randn(100)

fig,axes =plt.subplots(3,2,figsize=(12,10))
fig.suptitle("Various Data Visualixation in Python", fontsize=16,fontweight='bold')

# Line Chart
axes[0,0].plot(x,y, marker='o', color='blue')
axes[0,0].set_title("Line Chart")
axes[0,0].set_xlabel("X-axis")
axes[0,0].set_ylabel("Y-axis")

# Bar Chart
axes[0,1].bar(x,y, color='orange')
axes[0,1].set_title("Bar Chart")
axes[0,1].set_xlabel("Categories")
axes[0,1].set_ylabel("Value")


# Scatter Plot

axes[1,0].scatter(x,y, color='green')
axes[1,0].set_title("Scatter Plot")
axes[1,0].set_xlabel("X-axis")
axes[1,0].set_ylabel("Y-axis")

# Histogram

axes[1,1].hist(data,bins=10,color='purple', edgecolor='black')
axes[1,1].set_title("Histogram")
axes[1,1].set_xlabel("Value")
axes[1,1].set_ylabel("Frequency")

# Pie Chart
sizes=[25,35,20,20]
labels=['A','B','C','D']
colors=['gold', 'lightblue', 'lightgreen', 'pink']
axes[2,0].pie(sizes,labels=labels,colors=colors, autopct='%1.1f%%', startangle=140)
axes[2,0].set_title("Pie Chart")

# Heat Map

matrix_data = np.random.rand(5,5)
df=pd.DataFrame(matrix_data,columns=list("ABCDE"))
sns.heatmap(df, annot=True, cmap="coolwarm", ax=[2,1])
axes[2,1].set_title("Heat Map")
plt.tight_layout(rect=[0, 0, 1,0.96])

plt.show()







# plt.plot(x,y, marker='o', color='blue')
# plt.title("Line Chart")
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.show()


# plt.bar(x,y,color='orange')
# plt.title("Bar Chart")
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.show()


# plt.scatter(x,y,color='green')
# plt.title("Scatter Plot")
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.show()

# plt.hist(data,bins=10,color='purple', edgecolor='black')
# plt.title("Histogram")
# plt.xlabel("Value")
# plt.ylabel("Frequency")
# plt.show()


# sizes=[25,35,20,20]
# labels=['A','B','C','D']
# colors=['gold', 'lightblue', 'lightgreen', 'pink']
# plt.pie(sizes,labels=labels,colors=colors, autopct='%1.1f%%', startangle=140)
# plt.title("Pie Chart")
# plt.show()

# matrix_data = np.random.rand(5,5)
# df=pd.DataFrame(matrix_data,columns=list("ABCDE"))
# sns.heatmap(df, annot=True, cmap="coolwarm")
# plt.title("Heate Map")
# plt.show()



