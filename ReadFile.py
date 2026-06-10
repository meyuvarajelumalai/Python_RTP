import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np


np.random.seed(42)
dates = pd.date_range(start="2023-01-01", periods=10, freq='ME')
sales = np.random.randint(100, 500, size=10)
profit = np.random.randint(20, 100, size=10)
df = pd.DataFrame({"Date": dates, "Sales": sales, "Profit": profit,"category": np.random.choice(['A', 'B', 'C'], size=10)})



fig, axes=plt.subplots(3, 2, figsize=(12, 10))
fig.suptitle("Numpy and Pandas Visualization", fontsize=16, fontweight='bold')

# Line Chart Sales Over Time
axes[0,0].plot(df["Date"], df["Sales"], marker='o', color='blue')
axes[0,0].set_title("Sales Over Time")
axes[0,0].set_xlabel("Date")
axes[0,0].set_ylabel("Sales")
axes[0,0].tick_params(axis='x', rotation=45)











# For Bigger Data Sets
# np.random.seed(42)
# data = np.random.randn(100)

# Sample DataFrame Creation
# x= [1, 2, 3, 4, 5]
# y=[10, 15, 13, 17, 20]

# plt.plot(x, y, marker='o', color='blue')
# plt.title("Line Chart")
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.show()


# plt.bar(x, y, color='Orange')
# plt.title("Bar Chart")
# plt.xlabel("Categories")
# plt.ylabel("Values")
# plt.show()


# plt.scatter(x, y, color='green')
# plt.title("Scatter Plot")          
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.show()


# plt.hist(data, bins=10, color='purple', edgecolor='black')
# plt.title("Histogram")
# plt.xlabel("Values")
# plt.ylabel("Frequency")
# plt.show()



# size = [25, 35, 20, 20]
# labels = ['A', 'B', 'C', 'D']
# colors = ['gold', 'lightcoral', 'lightskyblue', 'lightgreen']
# plt.pie(size, labels=labels, colors=colors, autopct='%1.1f%%', startangle=140)
# plt.title("Pie Chart")  
# plt.show()


# matrix_data = np.random.rand(5, 5)
# df=pd.DataFrame(matrix_data, columns=list("ABCDE"))
# sns.heatmap(df, annot=True, cmap="coolwarm")
# plt.title("Heatmap")
# plt.show()










# data = {
    
    
#     "CustomerID": [101, 102, 103, 104, 105, 105],
#     "Name":["Raja","Vijay","Arun","Kumar","Sathish","Sathish"],
#     "Age":[23,45,34,22,43,43],
#     "purchase_amount":[250,300,400,150,200,200],
#     "Date:":["2023-01-15","2023-02-20","2023-03-10","2023-04-05","2023-05-12","2023-05-12"],
#     "city":["Chennai","Bangalore","Mumbai","Delhi","Hyderabad","Hyderabad"]
# }

# df=pd.DataFrame(data)
# df.to_excel("Sales_data.xlsx",index=False)
# print("DataFrame exported to Excel successfully.")


# dataFrame=pd.read_csv(r"D:\PythonProgrames\coffee_sales.csv")
# print(dataFrame)