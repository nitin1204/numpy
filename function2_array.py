import numpy as np
arr = np.array([1,2,3,4,5])
np.random.shuffle(arr) # shuffle
print(arr)

arr2 = np.array([1,2,2,4,4,3,2,5,6,4,7])
x = np.unique(arr2,return_index=True,return_counts=True) # unique
print(x)

arr3 = np.array([1,2,4,3,5,7])
y = np.resize(arr3,(3,2))
print(y)
print("flatten",y.flatten(order="F"))
print("ravel",y.ravel(order="A"))