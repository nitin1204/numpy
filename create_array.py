import numpy as np

x = [1,2,3,4,5]
y = np.array(x)
print(y) # one dimantion array
print(y.ndim , "daimation array") # dimantion print

ar = np.array([[1,2,3],[1,2,3]])
print(ar) # two dimation array
print(ar.ndim , "daimation array")

arr = np.array([[[1,2,3,4],[1,2,3,4],[1,2,3,4]]])
print(arr)
print(arr.ndim ,"daimation array")

marr = np.array([1,2,3,4,5],ndmin = 10)
print(marr) # multi daimation array
print(marr.ndim,"daimation array")

# diagonal array
arr_dr = np.eye(3)
print(arr_dr)
arr_dr1 = np.eye(3,5)
print(arr_dr1)

# linspace 
arr_lin = np.linspace(0,20,num= 5)
print(arr_lin)