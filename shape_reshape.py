import numpy as np
arr = np.array([12,3,34,5,6] ,ndmin = 4)
print(arr.shape)

arr1 = np.array([1,2,3,4,5,6])
print(arr1.reshape(2,3))
print(arr1.ndim)

arr2 = np.array([[1,2,3,4],[5,6,7,8]])
print(arr2)
print(arr2.ndim)
a = arr2.reshape(-1)
print(a)
print(a.ndim)