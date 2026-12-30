import numpy as np
numbers = np.array([10, 20, 30, 40, 50])
print(numbers)
print(np.mean(numbers))
print(np.sum(numbers))
print(np.max(numbers))
print(np.min(numbers))

#1D array
arr=np.array([10,20,30,40,50,60])
print(arr)

#2D array
arr2=np.array([[10,20,30],[40,50,60]])
print(arr2)
print(arr2.ndim)
print(arr2.shape)
print(arr2.size)

#creates an array of zeros
arr = np.zeros(5)
print(arr)

#creates an array of ones
arr = np.ones(5)
print(arr)