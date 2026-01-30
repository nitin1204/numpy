import numpy as np
arr = np.array([1,2,3,4])
copy = arr.copy()
arr[1] = 30
copy[2] = 20
print(arr)
print(copy)
print()

arr2 = np.array([1,2,3,4,5])
view = arr2.view()
arr2[1] = 30
print(arr2)
print(view)