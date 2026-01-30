import numpy as np

arr = np.array([1,2,3,4,5])
print(arr)
print(arr[3])
print(arr[2:-1])
print(arr[0:-1:2])
print()

arr1 = np.array([[1,2,3],[4,5,6]])
print(arr1)
print(arr1[0,1])
print(arr1[1,2])
print(arr1[0,1:])

print()

arr2 = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print(arr2)
print(arr2[1,1,1])
print(arr2[1,1,1:])