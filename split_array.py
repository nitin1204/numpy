import numpy as np
arr = np.array([1,2,3,4,5,6])
sp = np.array_split(arr,3)
print(arr)
print(sp)
print(type(sp))

arr2 = np.array([[1,2,3],[4,5,6]])
sp1 = np.array_split(arr2,3)
print(arr2)
print(sp1)