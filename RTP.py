# import pandas as pd
# import numpy as np
# df = pd.read_csv(r'D:\PythonProgrames\coffee_sales.csv')
# print(df)

# import numpy as np
# import pandas as pd


# data = {
#     "CustomerID":[101, 102, 103, 104, 105, 105],
#     "Name":["Naveen", "Raja", "Kanth", np.nan, "Anbu", "Anbu" ],
#     "Age":[25, np.nan, 35, 28, 22, 22],
#     "PurchaseAmount":[250.0, 400.0, np.nan, 150.0, 300.0, 300.0],
#     "Date":["2025-05-01", "2025-05-02", "2025-05-03", np.nan, "2025-05-04","2025-05-04"],
#     "City":["Chennai", "Kovai", "Madurai", "Karur","Trichy", "Trichy"]
# }

# # Creat dataFrame 

# df = pd.DataFrame(data)
# df.to_excel("Sales_data.xlsx", index=False)
# print("Sample excel File 'Sales_data.xlsx' Created.")




# import matplotlib.pyplot as plt
# import seaborn as sns
# import numpy as np
# import pandas as pd

# # For bigger datasets
# np.random.seed(42)
# data = np.random.randn(100)

# # # Sample Data
# x = [1, 2, 3, 4, 5]
# y = [10, 15, 13, 17, 20]

# plt.plot(x, y, marker='o', color='blue')
# plt.title("Line Chart")
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.show()

# plt.bar(x, y, color='orange')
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
# plt.xlabel("Value")
# plt.ylabel("Frequency")
# plt.show()


# sizes = [25, 35, 20, 20]
# labels = ['A', 'B', 'C', 'D']
# colors = ['gold', 'lightblue', 'lightgreen', 'pink']

# plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=140)
# plt.title("Pie Chart")
# plt.show()


# # Create sample data
# matrix_data = np.random.rand(5, 5)
# df = pd.DataFrame(matrix_data, columns=list("ABCDE"))

# sns.heatmap(df, annot=True, cmap="coolwarm")
# plt.title("Heatmap")
# plt.show()



import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --------------------
# 1. Create sample dataset with NumPy & Pandas
# --------------------
np.random.seed(42)  # reproducibility
dates = pd.date_range(start="2023-01-01", periods=10, freq="M")
sales = np.random.randint(100, 500, size=10)
profit = np.random.randint(20, 100, size=10)

# Create Pandas DataFrame
df = pd.DataFrame({
    "Date": dates,
    "Sales": sales,
    "Profit": profit,
    "Category": np.random.choice(["A", "B", "C"], size=10)
})
print("Sample DataFrame:")
print(df)
# 2. Visualization Dashboard
fig, axes = plt.subplots(3, 2, figsize=(12, 10))
fig.suptitle("NumPy + Pandas Data Visualization", fontsize=16, fontweight='bold')

# Line Chart - Sales over time
axes[0, 0].plot(df["Date"], df["Sales"], marker='o', color='blue')
axes[0, 0].set_title("Sales Over Time")
axes[0, 0].set_xlabel("Date")
axes[0, 0].set_ylabel("Sales")
axes[0, 0].tick_params(axis='x', rotation=45)

# Bar Chart - Profit by Category
profit_by_cat = df.groupby("Category")["Profit"].sum()
axes[0, 1].bar(profit_by_cat.index, profit_by_cat.values, color='orange')
axes[0, 1].set_title("Total Profit by Category")
axes[0, 1].set_xlabel("Category")
axes[0, 1].set_ylabel("Profit")

# Scatter Plot - Sales vs Profit
axes[1, 0].scatter(df["Sales"], df["Profit"], color='green')
axes[1, 0].set_title("Sales vs Profit")
axes[1, 0].set_xlabel("Sales")
axes[1, 0].set_ylabel("Profit")

# Histogram - Sales distribution
axes[1, 1].hist(df["Sales"], bins=5, color='purple', edgecolor='black')
axes[1, 1].set_title("Sales Distribution")
axes[1, 1].set_xlabel("Sales")
axes[1, 1].set_ylabel("Frequency")

# Pie Chart - Category share
category_counts = df["Category"].value_counts()
axes[2, 0].pie(category_counts, labels=category_counts.index, autopct='%1.1f%%', colors=['gold', 'lightblue', 'lightgreen'])
axes[2, 0].set_title("Category Share")

# Heatmap - Correlation between numeric columns
sns.heatmap(df[["Sales", "Profit"]].corr(), annot=True, cmap="coolwarm", ax=axes[2, 1])
axes[2, 1].set_title("Correlation Heatmap")

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.show()

# import pandas as pd
# import numpy as np

# # Sample raw data
# data = {
#     "CustomerID": [101, 102, 103, 104, 105, 105],
#     "Name": ["Alice", "Bob", "Charlie", np.nan, "Eve", "Eve"],
#     "Age": [25, np.nan, 35, 28, 22, 22],
#     "PurchaseAmount": [250.0, 400.0, np.nan, 150.0, 300.0, 300.0],
#     "Date": ["2024-05-01", "2024-05-02", "2024-05-03", np.nan, "2024-05-05", "2024-05-05"],
#     "City": ["New York", "Los Angeles", "Chicago", "Houston ", "new york", "new york"]
# }

# # Create DataFrame
# df = pd.DataFrame(data)

# # Save to Excel
# df.to_excel("sales_data.xlsx", index=False)
# print("Sample Excel file 'sales_data.xlsx' created.")

