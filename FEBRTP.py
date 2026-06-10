# CSV file reading and writing
# import pandas as pd
# import numpy as np
# df = pd.read_csv(r'D:\PythonProgrames\coffee_sales.csv')
# print(df)

# import pandas as pd
# import numpy as np

# data = {"customer_id": [101, 102, 103, 104, 105],
#         "customer_name": ["Alice", "Bob", "Charlie", "David", "Eve"],
#         "purchase_amount": [250, 150, 300, 200, 350],
#         "Date": ["2023-01-15", "2023-01-16", "2023-01-17", "2023-01-18", "2023-01-19"],
#         "city": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]}   
# df= pd.DataFrame(data)
# df.to_excel("SalesData.xlsx", index=False)
# print("DataFrame has been written to SalesData.xlsx")


import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# sample data

# larger dataset
np.random.seed(42)
data = np.random.rand(100)

X = [1, 2, 3, 4, 5 ]
Y = [10, 15, 13, 17, 20]

plt.plot(X, Y, marker='o', color='blue')
plt.title('Line Plot')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')   
plt.show()


plt.bar(X, Y, color='orange')
plt.title('Bar Chart')
plt.xlabel('Categories')
plt.ylabel('Values')
plt.show()


plt.scatter(X, Y, color='green')
plt.title('Scatter Plot')   
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.show()


plt.hist(data, bins=10, color='purple', edgecolor='black')
plt.title('Histogram')  
plt.xlabel('Value')
plt.ylabel('Frequency') 
plt.show()

size=[25,35,20,20]
labels=['A','B','C','D']
colours=['red','blue','green','yellow']
plt.pie(size, labels=labels, colors=colours, autopct='%1.1f%%', startangle=140)
plt.title('Pie Chart')
plt.show()


matrix_data= np.random.rand(5,5)
df=pd.DataFrame(matrix_data, columns=list("ABCDE"))
sns.heatmap(df, annot=True, cmap='coolwarm')
plt.title('Heatmap')
plt.show()



import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

np.random.seed(42)
dates = pd.date_range(start='2023-01-01', periods=10, freq='M')
sales = np.random.randint(100, 500, size=10)
profit = np.random.randint(20, 100, size=10)

df = pd.DataFrame({'Date': dates, 
                   'Sales': sales, 
                   'Profit': profit,
                   'category': np.random.choice(['A', 'B', 'C'], size=10)})

print("Sample Data Frame:")
print(df)


fig, axes = plt.subplots(3, 2, figsize=(12, 10))
fig.suptitle('Data Visualization Examples', fontsize=16, fontweight='bold')

axes[0, 0].plot(df['Date'], df['Sales'], marker='o', color='blue')
axes[0, 0].set_title('Line Plot')   
axes[0,0].set_xlabel('Date')
axes[0, 0].set_ylabel('Sales')
axes[0, 0].tick_params(axis='x', rotation=45)


profit_by_category = df.groupby('category')['Profit'].sum()
axes[0,1].bar(profit_by_category.index, profit_by_category.values, color='orange')
axes[0, 1].set_title('Total Profit by Category')
axes[0, 1].set_xlabel('Category')
axes[0, 1].set_ylabel('Profit')


axes[1, 0].scatter(df['Sales'], df['Profit'], color='green')
axes[1, 0].set_title('Sales vs Profit')
axes[1, 0].set_xlabel('Sales')
axes[1, 0].set_ylabel('Profit')

axes[1, 1].hist(df['Sales'], bins=5, color='purple', edgecolor='black')
axes[1, 1].set_title('Sales Distribution')
axes[1, 1].set_xlabel('Sales')
axes[1, 1].set_ylabel('Frequency')

categeory_counts = df['category'].value_counts()
axes[2, 0].pie(categeory_counts.values, labels=categeory_counts.index, colors=['red', 'blue', 'green'], autopct='%1.1f%%', startangle=140)
axes[2, 0].set_title('Category Distribution')

sns.heatmap(df[['sales', 'profit']].corr(), annot=True, cmap='coolwarm', ax=axes[2, 1])
axes[2, 1].set_title('Correlation Heatmap')

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.show()