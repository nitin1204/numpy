import numpy as np
arr = np.array([1,2,3,4])
print(arr)
for i in arr:
    print(i)

print()
arr2 = np.array([[1,2,3,4],[5,6,7,8]])
print(arr2)
for i in arr2:
    for j in i:
        print(j)

print()
arr3 = np.array([[[1,2,3],[4,5,6],[7,8,9]]])
print(arr3)
# for i in arr3:
#     for j in i:
#         for k in j:
#             print(k)
# same as 
# for i in np.nditer(arr3):
for i,d in np.ndenumerate(arr3):
    print(i,d)