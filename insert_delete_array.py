import numpy as np
arr = np.array([1,2,3,4,5])
print(arr)
i = np.insert(arr,3,8) # insert
i1 = np.insert(arr,(4,5),10) # insert
i2 = np.append(arr,30)
d = np.delete(arr,3) # delete
print(i)
print(i1)
print(i2)
print(d)

arr2 = np.array([[1,2,3],[4,5,6]]) # 2 daimention array insert
print(np.insert(arr2,2,56,axis=0))
print(np.insert(arr2,2,56,axis=1))
print(np.delete(arr2,[2],axis=1)) # delete