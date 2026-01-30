import numpy as np
arr = np.array([1,2,2,3,4,3,7,7,5,4,8])
s = np.where(arr == 2) # search
s1 = np.where(arr%2 == 0) # search
sort = np.sort(arr) # sort
print(s)
print(s1)
print(sort)
print()

ar2 = np.array([1,2,3,4,6,7,8])
ss = np.searchsorted(ar2,5) # 5 is add in index
print(ss)

arr3 = np.array(['a','d','b','c'])
print(np.sort(arr3)) # sort

f = [True,False,True,False] # filte
new_a = arr3[f]
print(new_a) 
