import numpy as np
arr = np.array([1,2,3,12,22,21] ,dtype= np.int8)
print(arr)
print("Data type:" ,arr.dtype)

arr1 = np.array(["a","b","c","d"])
print(arr1)
print("Data Type: ",arr1.dtype)

#type casting
arr2 = np.arange((4),dtype="f")
print(arr2)
print("Data type :",arr2.dtype)

arr3 = np.arange((5))
print(arr3)
new = np.float32(arr3)
print("Data type :",arr3.dtype)
print("Data type :",new.dtype)



