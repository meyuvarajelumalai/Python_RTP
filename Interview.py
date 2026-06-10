#import pandas as pd
# import numpy as np

# # Reade CSV File

# df = pd.read_csv(r'D:\PythonProgrames\coffee_sales.csv')
# print(df)

# # Create Data Farme

#



# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns

# np.random.seed(42)
# data = np.random.rand(100)

# x = [1, 2, 3, 4, 5]
# y = [10, 15, 13, 17,20]

# plt.plot(x, y, marker='o', color='blue')
# plt.title('Line Chart')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# plt.bar(x, y, color='orange')
# plt.title('Bar chart')
# plt.xlabel('Categories')
# plt.ylabel('Values')
# plt.show()

# plt.scatter(x, y, color='green')
# plt.title('Scatter Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# plt.hist(data, bins=15, color='purple', edgecolor='black')
# plt.title('Histogram')
# plt.xlabel('Value')     
# plt.ylabel('Frequency')
# plt.show()

# size = [25, 35, 20, 20]
# labels = ['A', 'B', 'C', 'D']
# colors = ['red', 'blue', 'green', 'orange']
# plt.pie(size, labels=labels, colors=colors, autopct='%1.1f%%', startangle=140)
# plt.title('Pie Chart')
# plt.show()

# matrix_data = np.random.rand(5, 5)
# pd.DataFrame(matrix_data, columns=list("ABCDE"))
# sns.heatmap(df, annot=True, cmap='coolwarm')
# plt.title('Heatmap')
# plt.show()



# Interview Programs

# String Occurrence Count

name = "Hello World Hello"
sub = "Hello" 
count = name.count(sub)
print(count)

# Character Occurrence Count

name = "interview"
char_count={}
for ch in name:
    if ch in char_count:
        char_count[ch] += 1
    else:
        char_count[ch] = 1
print(char_count)


# Reverse String

name = "Yuvaraj"
print(name[::-1])

# String Reverse using Loop
name = "python"
rev = ""
for ch in name:
    rev = ch + rev
print(rev)   
# Duplicate Removal
nums = [ 1, 2, 3, 4, 2, 5, 1, 6]
unique_nums = list(set(nums))
print(unique_nums)

# Polindrome Check String
name = "python"
if name == name[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
# Polindrome Check Number
num = 221 
original_num = num 
rev = 0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num //= 10
if original_num == rev:
    print("Palindrome")
else:
    print("Not Palindrome")
    
    