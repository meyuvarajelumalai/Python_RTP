import pandas as pd
import numpy as np  
import matplotlib.pyplot as plt
import seaborn as sns

# np.random.seed(42)
# data = np.random.rand(100)

# x = [1, 2, 3, 4, 5]
# y = [10, 15, 13, 17, 20]

# # Line Chart
# plt.plot(x, y, marker='o', color='blue')
# plt.title('Line Chart')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# # Bar Chart

# plt.bar(x, y, color='orange')
# plt.title("Bar Chart")
# plt.xlabel("Category")
# plt.ylabel("Values")
# plt.show()

# # Scatter Chart

# plt.scatter(x,y, color='green')
# plt.title("Scatter Plot")
# plt.xlabel("X-Axis")
# plt.ylabel("Y-Axis")
# plt.show()

# # Histogram Chart

# plt.hist(data, bins=15, color='purple', edgecolor='black')
# plt.title('Histograme')
# plt.xlabel("Value")
# plt.ylabel("Frequency")
# plt.show()

# # Pie Chart 

# size = [25, 35, 20, 20]
# labels = ['A', 'B', 'C', 'D']
# colors = ['red','blue', 'green', 'orange']
# plt.pie(size, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
# plt.title("Pie Chart")
# plt.show()

# # Heat Map

# matrix_data = np.random.rand(5,5)
# df=pd.DataFrame(matrix_data, columns=list('ABCDE'))
# sns.heatmap(df, annot=True, cmap='coolwarm')
# plt.title("Heat Map")
# plt.show()

np.random.seed(42)

dates = pd.date_range(start="2023-01-01", periods=10, freq="M")
sales = np.random.randint(100, 500, size=10)
profit = np.random.randint(20,100, size=10)

df = pd.DataFrame({
    "Date" : dates,
    "Sales" : sales,
    "Profit" : profit,
    "Category" : np.random.choice(["A","B","C"], size=10)
})
print("Sample DataFrame")
print(df)

fig, axes = plt.subplots(3, 2, figsize=(12, 10))
fig.suptitle("NumPy + Pandas Data Visuvalazation", fontsize=16, fontweight='bold')

# Line Chart - salse Over Time

axes[0,0].plot(df["Date"], df["Sales"], marker='o', color='blue')
axes[0,0].set_title("Sales Over Time")
axes[0,0].set_xlabel("Date")
axes[0,0].set_ylabel("Sales")
axes[0,0].tick_params(axis='x', rotation=45)

# Bar Chart - Profit By the Category
profit_by_cat = df.groupby("Category")["Profit"].sum()
axes[0,1].bar(profit_by_cat.index, profit_by_cat.values, color='orange')
axes[0,1].set_title("Total Profit By category")
axes[0,1].set_xlabel("Sales")
axes[0,1].set_ylabel("Profit")


plt.tight_layout(rect=[0,0,1,0.96])
plt.show()

 