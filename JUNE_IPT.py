import numpy as np

# Creating on Array
arr = np.array([10, 20, 30, 40, 50])
print("Original array:", arr)


arr = np.array([10, 20, 30, 40, 50])
print("Addition : ", arr+10)
print("Multiplication : ", arr*2)

print("SUM : ", np.sum(arr))
print("Average : ", np.mean(arr))

maatrix = np.array([[1, 2, 3], 
                    [4, 5, 6]])
print(maatrix)
print(maatrix.ndim)

print(np.arange(1,101))

num  = np.array([5, 2, 8, 1, 9])
print("Maximum value : ", np.max(num))
print("Minimum value : ", np.min(num))
print("Mean value : ", np.mean(num))

arr_index = np.array([10, 20, 30, 40, 50])
print(arr_index[0])  # Accessing the first element
print(arr_index[1:4])
print(arr_index[-1])
