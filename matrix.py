import numpy as np
mt = np.matrix([[1,2,3],[4,5,6],[1,2,3]])
mt2 = np.matrix([[1,2,3],[4,5,6],[1,2,3]])


print(mt)
print(mt2)
print()
print(mt*mt2) #sum of two matrix
print()
print(mt.dot(mt2)) #same as mt*mt2
print()

# matrix function
mt3 = np.matrix([[1,2,3],[4,5,6]])
print(mt3)
print(np.transpose(mt3)) #transpose
print(mt3.T)
print(np.swapaxes(mt3,0,0)) # swapaxes
print()


mt4 = np.matrix([[1,2],[3,4]])
print(np.linalg.inv(mt4)) # inverse
print()
print(np.linalg.matrix_power(mt4,2)) # power
print()
print(np.linalg.det(mt4)) # determinate
