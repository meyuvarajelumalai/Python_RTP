# csv file reading 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# df = pd.read_csv(r'D:\PythonProgrames\coffee_sales.csv')
# print(df)

# data = {
#     "customer_id": [101, 102, 103, 104, 105],
#     "customer_name": ["Alice", "Bob", "Charlie", "David", "Eve"],
#     "purchase_amount": [25.50, 40.00, 15.75, 60.00, 30.25],
#     "Date": ["2023-01-15", "2023-01-16", "2023-01-17", "2023-01-18", "2023-01-19"],
#     "City": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]  
# }

# df = pd.DataFrame(data)
# df.to_excel("Sales_data.xlsx", index=False)
# print("Data saved to Excel file.")

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Large dataset

np.random.seed(42)
data = np.random.rand(100)

x = [1, 2, 3, 4, 5]
y = [10, 15, 13, 17, 20]

plt.plot(x, y, marker='o', color='blue')
plt.title('Line Plot')
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()

plt.bar(x, y, color='orange')
plt.title('Bar Chart')
plt.xlabel("Category")
plt.ylabel("Values")
plt.show()


plt.scatter(x, y, color='green')
plt.title('Scatter Plot')
plt.xlabel("X-axis")    
plt.ylabel("Y-axis")
plt.show()

plt.hist(data, bins=15, color='purple', edgecolor='black')
plt.title('Histogram')
plt.xlabel("Value")     
plt.ylabel("Frequency")
plt.show()

size =[25, 35, 20, 20]
labels = ['A', 'B', 'C', 'D']
colors = ['red', 'blue', 'green', 'orange']
plt.pie(size, labels=labels, colors=colors, autopct='%1.1f%%', startangle=140)
plt.title('Pie Chart')  
plt.show()

matrix_data = np.random.rand(5,5)
df=pd.DataFrame(matrix_data, columns=list('ABCDE'))
sns.heatmap(df, annot=True, cmap='coolwarm')
plt.title('Heatmap')
plt.show()