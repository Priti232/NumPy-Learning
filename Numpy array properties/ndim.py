#when you want to know the dimension of the array

import numpy as np

arr1=np.array([1,2,3])
print(arr1)
print(arr1.ndim)  # 1 D array

arr2=np.array([[1,2,3],[4,5,6]])
print(arr2)
print(arr2.ndim) # 2D array


arr3=np.array([[[1,2,3],[4,5,6],[3,3,4]]])
print(arr3)
print(arr3.ndim) #3D array
